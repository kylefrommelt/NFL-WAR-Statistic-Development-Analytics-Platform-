"""
Offensive WAR Calculator

This module implements WAR calculations for all offensive positions:
QB, RB, WR, TE, and offensive line positions.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from .base_war import BaseWARCalculator, WARComponents


class OffensiveWAR(BaseWARCalculator):
    """
    Calculate WAR for offensive players using position-specific metrics.
    
    Handles QB, RB, WR, TE, and all offensive line positions with
    appropriate weighting for each position's unique contributions.
    """
    
    def __init__(self, season: int = 2024):
        super().__init__(season)
        self.epa_weights = self._initialize_epa_weights()
        
    def _initialize_epa_weights(self) -> Dict[str, float]:
        """Initialize EPA weighting factors for different play types."""
        return {
            'passing': 1.0,     # Base weight for passing EPA
            'rushing': 0.9,     # Slightly less valuable than passing
            'receiving': 1.1,   # Premium for creating separation
            'blocking': 0.7     # Important but less direct impact
        }
    
    def calculate_war(self, player_data: pd.DataFrame) -> WARComponents:
        """
        Calculate offensive WAR for a player.
        
        Args:
            player_data: DataFrame with columns:
                - position: Player position
                - snaps_played: Number of snaps
                - passing_epa: EPA from passing (QB only)
                - rushing_epa: EPA from rushing
                - receiving_epa: EPA from receiving
                - blocking_grade: Blocking performance grade
                - targets: Number of targets (receivers)
                - carries: Number of carries (RB)
                - dropbacks: Number of dropbacks (QB)
                - pressure_rate_allowed: % of pressures allowed (OL)
                
        Returns:
            WARComponents with offensive WAR breakdown
        """
        if len(player_data) == 0:
            return WARComponents()
            
        player = player_data.iloc[0]  # Assume single player data
        position = player.get('position', 'UNKNOWN')
        snaps = player.get('snaps_played', 0)
        
        # Calculate position-specific offensive value
        if position == 'QB':
            offensive_value = self._calculate_qb_value(player)
        elif position == 'RB':
            offensive_value = self._calculate_rb_value(player)
        elif position in ['WR', 'TE']:
            offensive_value = self._calculate_receiver_value(player)
        elif position in ['LT', 'LG', 'C', 'RG', 'RT']:
            offensive_value = self._calculate_oline_value(player)
        else:
            offensive_value = 0.0
            
        # Get standard WAR components
        positional_adj = self.get_positional_adjustment(position, snaps)
        replacement_runs = self.calculate_replacement_runs(snaps, position)
        context_adj = self._calculate_context_adjustment(player)
        
        # Calculate total runs and convert to WAR
        total_runs = offensive_value + positional_adj + replacement_runs + context_adj
        total_war = self.convert_to_wins(total_runs)
        
        # Determine confidence level
        confidence = self.calculate_confidence_level(snaps, position)
        
        return WARComponents(
            offensive_value=offensive_value,
            defensive_value=0.0,
            special_teams_value=0.0,
            positional_adjustment=positional_adj,
            context_adjustment=context_adj,
            replacement_level=replacement_runs,
            total_war=total_war,
            confidence_level=confidence
        )
    
    def _calculate_qb_value(self, player: pd.Series) -> float:
        """
        Calculate QB offensive value based on passing and rushing contributions.
        
        Args:
            player: Series with QB statistics
            
        Returns:
            Offensive runs above average
        """
        passing_epa = player.get('passing_epa', 0.0)
        rushing_epa = player.get('rushing_epa', 0.0)
        dropbacks = player.get('dropbacks', 1)
        carries = player.get('carries', 0)
        
        # EPA per play adjustments
        if dropbacks > 0:
            passing_value = passing_epa * self.epa_weights['passing']
        else:
            passing_value = 0.0
            
        if carries > 0:
            rushing_value = rushing_epa * self.epa_weights['rushing']
        else:
            rushing_value = 0.0
            
        # Additional QB-specific bonuses
        completion_pct = player.get('completion_pct', 0.0)
        cpoe = player.get('cpoe', 0.0)  # Completion % over expected
        
        # Bonus for accuracy (CPOE is already relative to expected)
        accuracy_bonus = cpoe * dropbacks * 0.05  # Small bonus per dropback
        
        # Pressure performance bonus
        pressure_epa = player.get('pressure_epa', 0.0)
        clean_pocket_epa = player.get('clean_pocket_epa', 0.0)
        
        # Reward QBs who perform well under pressure
        pressure_bonus = max(0, pressure_epa * 2.0)  # Double weight for pressure performance
        
        total_value = passing_value + rushing_value + accuracy_bonus + pressure_bonus
        
        # Convert EPA to runs (EPA is already in point units)
        return total_value
    
    def _calculate_rb_value(self, player: pd.Series) -> float:
        """
        Calculate RB offensive value from rushing, receiving, and blocking.
        
        Args:
            player: Series with RB statistics
            
        Returns:
            Offensive runs above average
        """
        rushing_epa = player.get('rushing_epa', 0.0)
        receiving_epa = player.get('receiving_epa', 0.0)
        carries = player.get('carries', 0)
        targets = player.get('targets', 0)
        
        # Base EPA values
        rushing_value = rushing_epa * self.epa_weights['rushing']
        receiving_value = receiving_epa * self.epa_weights['receiving']
        
        # Yards after contact bonus (shows individual skill)
        yac_over_expected = player.get('yac_over_expected', 0.0)
        yac_bonus = yac_over_expected * 0.8  # Moderate bonus for YAC
        
        # Broken tackle bonus
        broken_tackles = player.get('broken_tackles', 0)
        broken_tackle_bonus = broken_tackles * 1.2  # Each broken tackle worth ~1.2 runs
        
        # Pass protection value (if available)
        pass_pro_grade = player.get('pass_protection_grade', 0)
        if pass_pro_grade > 0:
            # Convert PFF-style grade (0-100) to runs
            pass_pro_value = (pass_pro_grade - 60) * 0.1  # Average = 60, each point = 0.1 runs
        else:
            pass_pro_value = 0.0
            
        total_value = (rushing_value + receiving_value + yac_bonus + 
                      broken_tackle_bonus + pass_pro_value)
        
        return total_value
    
    def _calculate_receiver_value(self, player: pd.Series) -> float:
        """
        Calculate WR/TE offensive value from receiving and blocking.
        
        Args:
            player: Series with receiver statistics
            
        Returns:
            Offensive runs above average
        """
        receiving_epa = player.get('receiving_epa', 0.0)
        targets = player.get('targets', 0)
        position = player.get('position', 'WR')
        
        # Base receiving value
        receiving_value = receiving_epa * self.epa_weights['receiving']
        
        # Separation bonus (creates opportunities)
        avg_separation = player.get('avg_separation', 0.0)
        separation_bonus = max(0, (avg_separation - 2.5) * targets * 0.15)  # Bonus for >2.5 yards
        
        # Contested catch bonus
        contested_catch_rate = player.get('contested_catch_rate', 0.0)
        contested_catches = player.get('contested_catches', 0)
        contested_bonus = contested_catches * contested_catch_rate * 0.8
        
        # Drop penalty
        drops = player.get('drops', 0)
        drop_penalty = drops * -2.0  # Each drop costs ~2 runs
        
        # Route running bonus (if tracked)
        route_grade = player.get('route_grade', 0)
        if route_grade > 0:
            route_bonus = (route_grade - 60) * 0.05  # Small bonus for route quality
        else:
            route_bonus = 0.0
            
        # TE blocking bonus
        blocking_bonus = 0.0
        if position == 'TE':
            blocking_grade = player.get('blocking_grade', 0)
            if blocking_grade > 0:
                blocking_bonus = (blocking_grade - 60) * 0.15  # Higher weight for TE blocking
                
        total_value = (receiving_value + separation_bonus + contested_bonus + 
                      drop_penalty + route_bonus + blocking_bonus)
        
        return total_value
    
    def _calculate_oline_value(self, player: pd.Series) -> float:
        """
        Calculate offensive line value from pass protection and run blocking.
        
        Args:
            player: Series with OL statistics
            
        Returns:
            Offensive runs above average
        """
        snaps = player.get('snaps_played', 0)
        position = player.get('position', 'OL')
        
        # Pass protection metrics
        pressures_allowed = player.get('pressures_allowed', 0)
        pass_block_snaps = player.get('pass_block_snaps', snaps * 0.6)  # Estimate if missing
        
        if pass_block_snaps > 0:
            pressure_rate = pressures_allowed / pass_block_snaps
            
            # Position-specific expected pressure rates
            expected_rates = {
                'LT': 0.065,  # Left tackles face best pass rushers
                'LG': 0.055,  # Guards typically lower pressure rates
                'C': 0.045,   # Centers rarely pressured directly
                'RG': 0.055,  # Similar to left guard
                'RT': 0.070   # Right tackles face good rushers too
            }
            
            league_avg_pressure = expected_rates.get(position, 0.060)
            pressure_value = (league_avg_pressure - pressure_rate) * pass_block_snaps * 2.8
        else:
            pressure_value = 0.0
            
        # Sacks allowed (more severe than pressures)
        sacks_allowed = player.get('sacks_allowed', 0)
        sack_penalty = sacks_allowed * -9.0  # Each sack costs ~9 runs
        
        # QB hits allowed (between pressure and sack)
        qb_hits_allowed = player.get('qb_hits_allowed', 0)
        hit_penalty = qb_hits_allowed * -2.5
        
        # Run blocking grade and metrics
        run_block_grade = player.get('run_blocking_grade', 0)
        if run_block_grade > 0:
            # Position-specific run blocking importance
            run_weights = {
                'LT': 0.15,   # Less run blocking responsibility
                'LG': 0.25,   # More run blocking
                'C': 0.30,    # Key for run game communication
                'RG': 0.25,   # Heavy run blocking
                'RT': 0.20    # Moderate run blocking
            }
            weight = run_weights.get(position, 0.20)
            run_block_value = (run_block_grade - 60) * weight
        else:
            run_block_value = 0.0
            
        # Double team handling (advanced metric)
        double_teams_faced = player.get('double_teams_faced', 0)
        if double_teams_faced > 0 and position in ['LT', 'RT']:
            # Tackles who draw double teams help teammates
            double_team_bonus = double_teams_faced * 0.3
        else:
            double_team_bonus = 0.0
            
        # Penalty adjustment (position-specific impact)
        penalties = player.get('penalties', 0)
        penalty_yards = player.get('penalty_yards', 0)
        
        # False starts are worse for interior linemen (kill plays)
        false_starts = player.get('false_starts', 0)
        holds = player.get('holds', penalties - false_starts)
        
        if position in ['LG', 'C', 'RG']:
            penalty_cost = false_starts * -2.5 + holds * -1.8 + penalty_yards * -0.12
        else:  # Tackles
            penalty_cost = false_starts * -2.0 + holds * -2.2 + penalty_yards * -0.12
            
        # Consistency bonus (games without pressure/sack allowed)
        clean_games = player.get('clean_games', 0)
        games_played = player.get('games_played', 16)
        if games_played > 0:
            clean_rate = clean_games / games_played
            if clean_rate > 0.4:  # 40%+ clean games is excellent
                consistency_bonus = (clean_rate - 0.4) * games_played * 1.5
            else:
                consistency_bonus = 0.0
        else:
            consistency_bonus = 0.0
            
        # Position-specific value multipliers
        position_multipliers = {
            'LT': 1.25,   # Protect QB's blind side
            'C': 1.15,    # Anchor and communication  
            'RT': 1.10,   # Pass protection importance
            'LG': 1.05,   # Solid but less critical
            'RG': 1.05    # Solid but less critical
        }
        
        position_multiplier = position_multipliers.get(position, 1.0)
        
        total_value = ((pressure_value + sack_penalty + hit_penalty + run_block_value + 
                       double_team_bonus + penalty_cost + consistency_bonus) * position_multiplier)
        
        return total_value
    
    def _calculate_context_adjustment(self, player: pd.Series) -> float:
        """
        Calculate context adjustments based on game situation and supporting cast.
        
        Args:
            player: Series with context statistics
            
        Returns:
            Context adjustment in runs
        """
        # Game script adjustment
        game_script = player.get('avg_game_script', 0.0)  # Positive = leading, negative = trailing
        
        # Players performing well while trailing get bonus (harder situations)
        if game_script < -3:  # Often trailing
            context_bonus = 2.0
        elif game_script > 3:  # Often leading
            context_bonus = -1.0  # Slightly easier situations
        else:
            context_bonus = 0.0
            
        # Strength of schedule adjustment
        opponent_strength = player.get('opponent_dvoa', 0.0)  # Average opponent DVOA faced
        if opponent_strength > 0.1:  # Faced strong defenses
            sos_bonus = 3.0
        elif opponent_strength < -0.1:  # Faced weak defenses
            sos_bonus = -2.0
        else:
            sos_bonus = 0.0
            
        # Supporting cast adjustment (if available)
        supporting_cast_grade = player.get('supporting_cast_grade', 0)
        if supporting_cast_grade > 0:
            # Poor supporting cast = bonus, great cast = penalty
            cast_adjustment = (50 - supporting_cast_grade) * 0.1
        else:
            cast_adjustment = 0.0
            
        return context_bonus + sos_bonus + cast_adjustment