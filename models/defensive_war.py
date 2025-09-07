"""
Defensive WAR Calculator

This module implements WAR calculations for all defensive positions:
Edge rushers, defensive tackles, linebackers, cornerbacks, and safeties.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from .base_war import BaseWARCalculator, WARComponents


class DefensiveWAR(BaseWARCalculator):
    """
    Calculate WAR for defensive players using position-specific metrics.
    
    Handles EDGE, DT, LB, CB, FS, SS with appropriate weighting
    for each position's unique contributions to team defense.
    """
    
    def __init__(self, season: int = 2024):
        super().__init__(season)
        self.defensive_weights = self._initialize_defensive_weights()
        
    def _initialize_defensive_weights(self) -> Dict[str, float]:
        """Initialize weighting factors for different defensive contributions."""
        return {
            'pass_rush': 1.2,      # High value for quarterback pressure
            'run_defense': 1.0,    # Base weight for run stopping
            'coverage': 1.1,       # Premium for coverage ability
            'tackling': 0.8,       # Important but less impact than other skills
            'turnovers': 2.0       # High value for creating turnovers
        }
    
    def calculate_war(self, player_data: pd.DataFrame) -> WARComponents:
        """
        Calculate defensive WAR for a player.
        
        Args:
            player_data: DataFrame with columns:
                - position: Player position (EDGE, DT, LB, CB, FS, SS)
                - snaps_played: Number of defensive snaps
                - tackles: Total tackles
                - assists: Tackle assists
                - missed_tackles: Missed tackles
                - sacks: Sacks recorded
                - qb_hits: QB hits (pressure without sack)
                - hurries: QB hurries
                - pass_breakups: Pass breakups
                - interceptions: Interceptions
                - forced_fumbles: Forced fumbles
                - fumble_recoveries: Fumble recoveries
                - targets_allowed: Targets in coverage (DB/LB)
                - completion_pct_allowed: Completion % in coverage
                - yards_allowed: Yards allowed in coverage
                - tds_allowed: TDs allowed in coverage
                - coverage_grade: Coverage performance grade
                - run_defense_grade: Run defense grade
                - pass_rush_grade: Pass rush grade
                
        Returns:
            WARComponents with defensive WAR breakdown
        """
        if len(player_data) == 0:
            return WARComponents()
            
        player = player_data.iloc[0]
        position = player.get('position', 'UNKNOWN')
        snaps = player.get('snaps_played', 0)
        
        # Calculate position-specific defensive value
        if position in ['EDGE', 'DE']:
            defensive_value = self._calculate_edge_value(player)
        elif position in ['DT', 'NT']:
            defensive_value = self._calculate_dt_value(player)
        elif position in ['LB', 'OLB', 'MLB', 'ILB']:
            defensive_value = self._calculate_lb_value(player)
        elif position in ['CB']:
            defensive_value = self._calculate_cb_value(player)
        elif position in ['FS', 'SS']:
            defensive_value = self._calculate_safety_value(player)
        else:
            defensive_value = 0.0
            
        # Get standard WAR components
        positional_adj = self.get_positional_adjustment(position, snaps)
        replacement_runs = self.calculate_replacement_runs(snaps, position)
        context_adj = self._calculate_defensive_context_adjustment(player)
        
        # Calculate total runs and convert to WAR
        total_runs = defensive_value + positional_adj + replacement_runs + context_adj
        total_war = self.convert_to_wins(total_runs)
        
        # Determine confidence level
        confidence = self.calculate_confidence_level(snaps, position)
        
        return WARComponents(
            offensive_value=0.0,
            defensive_value=defensive_value,
            special_teams_value=0.0,
            positional_adjustment=positional_adj,
            context_adjustment=context_adj,
            replacement_level=replacement_runs,
            total_war=total_war,
            confidence_level=confidence
        )
    
    def _calculate_edge_value(self, player: pd.Series) -> float:
        """Calculate EDGE rusher defensive value (pass rush + run defense)."""
        snaps = player.get('snaps_played', 0)
        
        # Pass rush production
        sacks = player.get('sacks', 0)
        qb_hits = player.get('qb_hits', 0)
        hurries = player.get('hurries', 0)
        
        # Calculate pressure rate and value
        pass_rush_snaps = snaps * 0.65  # ~65% of snaps are pass plays
        if pass_rush_snaps > 0:
            pressure_rate = (sacks + qb_hits + hurries) / pass_rush_snaps
            # League average pressure rate ~10-12%
            league_avg_pressure = 0.11
            pressure_value = (pressure_rate - league_avg_pressure) * pass_rush_snaps * 8.0
        else:
            pressure_value = 0.0
            
        # Sack bonus (more valuable than other pressures)
        sack_bonus = sacks * 6.0  # Each sack worth ~6 runs
        
        # Run defense
        tackles = player.get('tackles', 0)
        assists = player.get('assists', 0)
        missed_tackles = player.get('missed_tackles', 0)
        
        total_tackle_attempts = tackles + assists + missed_tackles
        if total_tackle_attempts > 0:
            tackle_rate = (tackles + assists * 0.5) / total_tackle_attempts
            # Good EDGE tacklers ~85% rate
            league_avg_tackle = 0.82
            tackle_value = (tackle_rate - league_avg_tackle) * total_tackle_attempts * 2.0
        else:
            tackle_value = 0.0
            
        # Turnover creation
        forced_fumbles = player.get('forced_fumbles', 0)
        fumble_recoveries = player.get('fumble_recoveries', 0)
        turnover_value = (forced_fumbles * 8.0 + fumble_recoveries * 6.0)
        
        # Apply positional weights
        total_value = (pressure_value * self.defensive_weights['pass_rush'] + 
                      sack_bonus + 
                      tackle_value * self.defensive_weights['run_defense'] + 
                      turnover_value * self.defensive_weights['turnovers'])
        
        return total_value
    
    def _calculate_dt_value(self, player: pd.Series) -> float:
        """Calculate defensive tackle value (run defense + interior pass rush)."""
        snaps = player.get('snaps_played', 0)
        
        # Run defense (primary responsibility)
        tackles = player.get('tackles', 0)
        assists = player.get('assists', 0)
        missed_tackles = player.get('missed_tackles', 0)
        run_defense_grade = player.get('run_defense_grade', 0)
        
        # Run stopping value
        if run_defense_grade > 0:
            run_value = (run_defense_grade - 60) * 0.25  # DT run defense very important
        else:
            run_value = 0.0
            
        # Interior pass rush
        sacks = player.get('sacks', 0)
        qb_hits = player.get('qb_hits', 0)
        hurries = player.get('hurries', 0)
        
        # Interior pressure is harder to generate, so more valuable per instance
        pressure_value = sacks * 8.0 + qb_hits * 2.5 + hurries * 1.0
        
        # Tackle efficiency
        total_tackle_attempts = tackles + assists + missed_tackles
        if total_tackle_attempts > 0:
            tackle_rate = (tackles + assists * 0.5) / total_tackle_attempts
            tackle_value = (tackle_rate - 0.85) * total_tackle_attempts * 1.5
        else:
            tackle_value = 0.0
            
        # Turnover creation
        forced_fumbles = player.get('forced_fumbles', 0)
        fumble_recoveries = player.get('fumble_recoveries', 0)
        turnover_value = (forced_fumbles * 8.0 + fumble_recoveries * 6.0)
        
        total_value = (run_value * self.defensive_weights['run_defense'] + 
                      pressure_value * self.defensive_weights['pass_rush'] * 0.8 +  # Lower weight than EDGE
                      tackle_value * self.defensive_weights['tackling'] + 
                      turnover_value * self.defensive_weights['turnovers'])
        
        return total_value
    
    def _calculate_lb_value(self, player: pd.Series) -> float:
        """Calculate linebacker value (run defense + coverage + pass rush)."""
        snaps = player.get('snaps_played', 0)
        
        # Run defense
        tackles = player.get('tackles', 0)
        assists = player.get('assists', 0)
        missed_tackles = player.get('missed_tackles', 0)
        
        total_tackle_attempts = tackles + assists + missed_tackles
        if total_tackle_attempts > 0:
            tackle_rate = (tackles + assists * 0.5) / total_tackle_attempts
            tackle_value = (tackle_rate - 0.83) * total_tackle_attempts * 2.5  # LBs should tackle well
        else:
            tackle_value = 0.0
            
        # Coverage (key for modern LBs)
        targets_allowed = player.get('targets_allowed', 0)
        completion_pct_allowed = player.get('completion_pct_allowed', 0.0)
        yards_allowed = player.get('yards_allowed', 0)
        tds_allowed = player.get('tds_allowed', 0)
        pass_breakups = player.get('pass_breakups', 0)
        
        if targets_allowed > 0:
            # Good LB coverage ~65% completion allowed
            completion_value = (0.65 - completion_pct_allowed) * targets_allowed * 2.0
            yards_per_target = yards_allowed / targets_allowed
            # Average ~7 yards per target for LBs
            yards_value = (7.0 - yards_per_target) * targets_allowed * 0.3
        else:
            completion_value = 0.0
            yards_value = 0.0
            
        coverage_value = completion_value + yards_value + pass_breakups * 2.0 - tds_allowed * 12.0
        
        # Pass rush (situational for LBs)
        sacks = player.get('sacks', 0)
        qb_hits = player.get('qb_hits', 0)
        hurries = player.get('hurries', 0)
        
        pressure_value = sacks * 6.0 + qb_hits * 1.5 + hurries * 0.8
        
        # Turnovers
        interceptions = player.get('interceptions', 0)
        forced_fumbles = player.get('forced_fumbles', 0)
        fumble_recoveries = player.get('fumble_recoveries', 0)
        
        turnover_value = (interceptions * 10.0 + forced_fumbles * 8.0 + fumble_recoveries * 6.0)
        
        total_value = (tackle_value * self.defensive_weights['tackling'] + 
                      coverage_value * self.defensive_weights['coverage'] + 
                      pressure_value * self.defensive_weights['pass_rush'] * 0.6 +  # Limited pass rush role
                      turnover_value * self.defensive_weights['turnovers'])
        
        return total_value
    
    def _calculate_cb_value(self, player: pd.Series) -> float:
        """Calculate cornerback value (primarily coverage)."""
        # Coverage metrics
        targets_allowed = player.get('targets_allowed', 0)
        completion_pct_allowed = player.get('completion_pct_allowed', 0.0)
        yards_allowed = player.get('yards_allowed', 0)
        tds_allowed = player.get('tds_allowed', 0)
        pass_breakups = player.get('pass_breakups', 0)
        interceptions = player.get('interceptions', 0)
        
        if targets_allowed > 0:
            # Elite CBs allow ~50% completion, average ~60%
            completion_value = (0.60 - completion_pct_allowed) * targets_allowed * 3.0
            
            # Average ~8-9 yards per target allowed
            yards_per_target = yards_allowed / targets_allowed
            yards_value = (8.5 - yards_per_target) * targets_allowed * 0.4
            
            # Target rate adjustment (fewer targets can indicate good coverage)
            snaps = player.get('snaps_played', 0)
            if snaps > 0:
                target_rate = targets_allowed / (snaps * 0.65)  # 65% pass plays
                # Lower target rate is generally good for CBs
                if target_rate < 0.12:  # Low target rate bonus
                    target_bonus = (0.12 - target_rate) * snaps * 0.65 * 1.5
                else:
                    target_bonus = 0.0
            else:
                target_bonus = 0.0
        else:
            completion_value = 0.0
            yards_value = 0.0
            target_bonus = 0.0
            
        # Ball skills
        ball_skills_value = pass_breakups * 3.0 + interceptions * 12.0
        
        # TD prevention (very important)
        td_value = -tds_allowed * 15.0
        
        # Run support (secondary for CBs)
        tackles = player.get('tackles', 0)
        assists = player.get('assists', 0)
        missed_tackles = player.get('missed_tackles', 0)
        
        total_tackle_attempts = tackles + assists + missed_tackles
        if total_tackle_attempts > 0:
            tackle_rate = (tackles + assists * 0.5) / total_tackle_attempts
            # CBs miss more tackles in run support, average ~75%
            tackle_value = (tackle_rate - 0.75) * total_tackle_attempts * 1.0
        else:
            tackle_value = 0.0
            
        total_value = ((completion_value + yards_value + target_bonus + ball_skills_value + td_value) * 
                      self.defensive_weights['coverage'] + 
                      tackle_value * self.defensive_weights['tackling'] * 0.5)  # Limited run support
        
        return total_value
    
    def _calculate_safety_value(self, player: pd.Series) -> float:
        """Calculate safety value (coverage + run support + versatility)."""
        position = player.get('position', 'FS')
        
        # Coverage (important for both FS and SS)
        targets_allowed = player.get('targets_allowed', 0)
        completion_pct_allowed = player.get('completion_pct_allowed', 0.0)
        yards_allowed = player.get('yards_allowed', 0)
        tds_allowed = player.get('tds_allowed', 0)
        pass_breakups = player.get('pass_breakups', 0)
        interceptions = player.get('interceptions', 0)
        
        if targets_allowed > 0:
            # Safeties typically allow ~65% completion
            completion_value = (0.65 - completion_pct_allowed) * targets_allowed * 2.5
            
            # Average ~10 yards per target for safeties
            yards_per_target = yards_allowed / targets_allowed
            yards_value = (10.0 - yards_per_target) * targets_allowed * 0.3
        else:
            completion_value = 0.0
            yards_value = 0.0
            
        # Ball skills (critical for safeties)
        ball_skills_value = pass_breakups * 3.5 + interceptions * 14.0
        td_value = -tds_allowed * 18.0  # TDs over the top are very costly
        
        coverage_total = completion_value + yards_value + ball_skills_value + td_value
        
        # Run support (more important for SS)
        tackles = player.get('tackles', 0)
        assists = player.get('assists', 0)
        missed_tackles = player.get('missed_tackles', 0)
        
        total_tackle_attempts = tackles + assists + missed_tackles
        if total_tackle_attempts > 0:
            tackle_rate = (tackles + assists * 0.5) / total_tackle_attempts
            # Safeties should tackle well, ~80% rate
            tackle_value = (tackle_rate - 0.80) * total_tackle_attempts * 2.0
        else:
            tackle_value = 0.0
            
        # Position-specific adjustments
        if position == 'FS':
            # Free safeties: higher coverage weight, lower run support
            coverage_weight = 1.2
            tackle_weight = 0.7
        else:  # SS
            # Strong safeties: balanced coverage and run support
            coverage_weight = 1.0
            tackle_weight = 1.0
            
        # Blitz ability (occasional for safeties)
        sacks = player.get('sacks', 0)
        qb_hits = player.get('qb_hits', 0)
        pressure_value = sacks * 5.0 + qb_hits * 1.2
        
        # Turnover creation
        forced_fumbles = player.get('forced_fumbles', 0)
        fumble_recoveries = player.get('fumble_recoveries', 0)
        turnover_value = forced_fumbles * 8.0 + fumble_recoveries * 6.0
        
        total_value = (coverage_total * self.defensive_weights['coverage'] * coverage_weight + 
                      tackle_value * self.defensive_weights['tackling'] * tackle_weight + 
                      pressure_value * self.defensive_weights['pass_rush'] * 0.3 +  # Limited pass rush
                      turnover_value * self.defensive_weights['turnovers'])
        
        return total_value
    
    def _calculate_defensive_context_adjustment(self, player: pd.Series) -> float:
        """Calculate context adjustments for defensive players."""
        
        # Opponent strength adjustment
        opponent_offense_dvoa = player.get('opponent_offense_dvoa', 0.0)
        if opponent_offense_dvoa > 0.1:  # Faced strong offenses
            sos_bonus = 4.0
        elif opponent_offense_dvoa < -0.1:  # Faced weak offenses
            sos_bonus = -2.5
        else:
            sos_bonus = 0.0
            
        # Defensive unit quality adjustment
        unit_grade = player.get('defensive_unit_grade', 0)
        if unit_grade > 0:
            # Poor defensive unit = individual player gets bonus
            unit_adjustment = (50 - unit_grade) * 0.08
        else:
            unit_adjustment = 0.0
            
        # Game script impact (defenses facing more plays get more opportunities)
        avg_game_script = player.get('avg_game_script', 0.0)
        if avg_game_script < -3:  # Team often trailing (more pass plays to defend)
            script_bonus = 1.5
        elif avg_game_script > 3:  # Team often leading (more run plays)
            script_bonus = -0.5
        else:
            script_bonus = 0.0
            
        return sos_bonus + unit_adjustment + script_bonus