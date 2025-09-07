"""
Special Teams WAR Calculator

This module implements WAR calculations for special teams positions:
Kickers, Punters, Long Snappers, and special teams coverage/return specialists.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from .base_war import BaseWARCalculator, WARComponents


class SpecialTeamsWAR(BaseWARCalculator):
    """
    Calculate WAR for special teams players.
    
    Handles K, P, LS, and special teams specialists with appropriate
    weighting for field position impact and scoring efficiency.
    """
    
    def __init__(self, season: int = 2024):
        super().__init__(season)
        self.st_weights = self._initialize_st_weights()
        
    def _initialize_st_weights(self) -> Dict[str, float]:
        """Initialize weighting factors for special teams contributions."""
        return {
            'field_goals': 1.0,     # Direct scoring impact
            'extra_points': 0.3,    # Lower difficulty/impact
            'punting': 0.8,         # Field position impact
            'kickoffs': 0.4,        # Field position, less critical
            'returns': 1.2,         # High impact when they happen
            'coverage': 0.6         # Important but limited opportunities
        }
    
    def calculate_war(self, player_data: pd.DataFrame) -> WARComponents:
        """
        Calculate special teams WAR for a player.
        
        Args:
            player_data: DataFrame with position-specific columns:
            
            For Kickers (K):
                - fg_attempts: Field goal attempts by distance
                - fg_made: Field goals made by distance  
                - xp_attempts: Extra point attempts
                - xp_made: Extra points made
                - kickoff_touchbacks: Kickoff touchbacks
                - kickoff_average: Average kickoff distance
                
            For Punters (P):
                - punt_attempts: Number of punts
                - gross_yards: Total gross punt yards
                - net_yards: Total net punt yards
                - inside_20: Punts inside the 20
                - touchbacks: Punt touchbacks (bad)
                - blocked_punts: Punts blocked
                - hang_time: Average hang time
                
            For Long Snappers (LS):
                - snap_attempts: Total snaps
                - bad_snaps: Poor snaps
                - blocked_kicks: Kicks blocked due to snap
                
            For Coverage/Return Specialists:
                - return_yards: Return yards
                - return_attempts: Return attempts  
                - return_tds: Return touchdowns
                - tackles: Special teams tackles
                - coverage_snaps: Coverage unit snaps
                
        Returns:
            WARComponents with special teams WAR breakdown
        """
        if len(player_data) == 0:
            return WARComponents()
            
        player = player_data.iloc[0]
        position = player.get('position', 'UNKNOWN')
        
        # Calculate position-specific special teams value
        if position == 'K':
            st_value = self._calculate_kicker_value(player)
            snaps = player.get('fg_attempts', 0) + player.get('xp_attempts', 0)
        elif position == 'P':
            st_value = self._calculate_punter_value(player)
            snaps = player.get('punt_attempts', 0)
        elif position == 'LS':
            st_value = self._calculate_long_snapper_value(player)
            snaps = player.get('snap_attempts', 0)
        else:  # Return/Coverage specialist
            st_value = self._calculate_specialist_value(player)
            snaps = player.get('coverage_snaps', 0) + player.get('return_attempts', 0)
            
        # Special teams players don't get traditional positional adjustments
        # They're evaluated purely on their ST contribution
        positional_adj = self.get_positional_adjustment(position, snaps)
        replacement_runs = self.calculate_replacement_runs(snaps, position)
        context_adj = self._calculate_st_context_adjustment(player)
        
        # Calculate total runs and convert to WAR
        total_runs = st_value + positional_adj + replacement_runs + context_adj
        total_war = self.convert_to_wins(total_runs)
        
        # Determine confidence level
        confidence = self.calculate_confidence_level(snaps, position)
        
        return WARComponents(
            offensive_value=0.0,
            defensive_value=0.0,
            special_teams_value=st_value,
            positional_adjustment=positional_adj,
            context_adjustment=context_adj,
            replacement_level=replacement_runs,
            total_war=total_war,
            confidence_level=confidence
        )
    
    def _calculate_kicker_value(self, player: pd.Series) -> float:
        """Calculate kicker value based on field goal accuracy and range."""
        
        # Field goal value by distance bands
        fg_value = 0.0
        distance_bands = [
            ('fg_0_29', 3.0, 0.95),    # Short FGs: 3 points, 95% expected
            ('fg_30_39', 3.0, 0.90),   # Medium FGs: 3 points, 90% expected  
            ('fg_40_49', 3.0, 0.80),   # Long FGs: 3 points, 80% expected
            ('fg_50_plus', 3.0, 0.65)  # Very long FGs: 3 points, 65% expected
        ]
        
        for distance_key, points, expected_rate in distance_bands:
            attempts_key = distance_key.replace('fg_', 'fga_')
            made = player.get(distance_key, 0)
            attempts = player.get(attempts_key, 0)
            
            if attempts > 0:
                actual_rate = made / attempts
                value_per_attempt = points * (actual_rate - expected_rate)
                fg_value += value_per_attempt * attempts
                
        # Extra point value
        xp_made = player.get('xp_made', 0)
        xp_attempts = player.get('xp_attempts', 0)
        
        if xp_attempts > 0:
            xp_rate = xp_made / xp_attempts
            expected_xp_rate = 0.95  # Should make 95% of XPs
            xp_value = (xp_rate - expected_xp_rate) * xp_attempts * 1.0
        else:
            xp_value = 0.0
            
        # Kickoff value (field position impact)
        kickoff_touchbacks = player.get('kickoff_touchbacks', 0)
        total_kickoffs = player.get('total_kickoffs', 0)
        
        if total_kickoffs > 0:
            touchback_rate = kickoff_touchbacks / total_kickoffs
            # Good touchback rate ~70%
            expected_touchback_rate = 0.70
            # Each extra touchback worth ~0.5 runs (field position)
            kickoff_value = (touchback_rate - expected_touchback_rate) * total_kickoffs * 0.5
        else:
            kickoff_value = 0.0
            
        # Apply weights
        total_value = (fg_value * self.st_weights['field_goals'] + 
                      xp_value * self.st_weights['extra_points'] + 
                      kickoff_value * self.st_weights['kickoffs'])
        
        return total_value
    
    def _calculate_punter_value(self, player: pd.Series) -> float:
        """Calculate punter value based on field position impact."""
        
        punt_attempts = player.get('punt_attempts', 0)
        if punt_attempts == 0:
            return 0.0
            
        # Net yards per punt (most important metric)
        net_yards = player.get('net_yards', 0)
        net_per_punt = net_yards / punt_attempts
        
        # League average net ~40 yards per punt
        league_avg_net = 40.0
        net_value = (net_per_punt - league_avg_net) * punt_attempts * 0.15
        
        # Inside 20 percentage
        inside_20 = player.get('inside_20', 0)
        inside_20_rate = inside_20 / punt_attempts
        
        # Good punters get ~45% inside 20
        expected_inside_20 = 0.45
        inside_20_value = (inside_20_rate - expected_inside_20) * punt_attempts * 2.0
        
        # Touchback penalty
        touchbacks = player.get('touchbacks', 0)
        touchback_rate = touchbacks / punt_attempts
        
        # Should keep touchbacks under 10%
        expected_touchback_rate = 0.10
        touchback_penalty = max(0, (touchback_rate - expected_touchback_rate)) * punt_attempts * -3.0
        
        # Blocked punt penalty
        blocked_punts = player.get('blocked_punts', 0)
        blocked_penalty = blocked_punts * -8.0  # Very bad
        
        # Hang time bonus (helps coverage)
        avg_hang_time = player.get('hang_time', 0.0)
        if avg_hang_time > 0:
            # Good hang time ~4.5 seconds
            expected_hang_time = 4.5
            hang_time_value = (avg_hang_time - expected_hang_time) * punt_attempts * 0.8
        else:
            hang_time_value = 0.0
            
        total_value = ((net_value + inside_20_value + touchback_penalty + 
                       blocked_penalty + hang_time_value) * self.st_weights['punting'])
        
        return total_value
    
    def _calculate_long_snapper_value(self, player: pd.Series) -> float:
        """Calculate long snapper value (consistency-based)."""
        
        snap_attempts = player.get('snap_attempts', 0)
        if snap_attempts == 0:
            return 0.0
            
        bad_snaps = player.get('bad_snaps', 0)
        blocked_kicks = player.get('blocked_kicks_due_to_snap', 0)
        
        # Bad snap rate (should be very low)
        bad_snap_rate = bad_snaps / snap_attempts
        expected_bad_snap_rate = 0.02  # Should be under 2%
        
        bad_snap_penalty = max(0, (bad_snap_rate - expected_bad_snap_rate)) * snap_attempts * -5.0
        
        # Blocked kicks due to snap
        blocked_penalty = blocked_kicks * -10.0
        
        # Consistency bonus for high-volume, clean snappers
        if snap_attempts > 50 and bad_snap_rate < 0.01:
            consistency_bonus = 3.0
        else:
            consistency_bonus = 0.0
            
        total_value = bad_snap_penalty + blocked_penalty + consistency_bonus
        
        return total_value
    
    def _calculate_specialist_value(self, player: pd.Series) -> float:
        """Calculate return/coverage specialist value."""
        
        specialist_value = 0.0
        
        # Return value
        return_attempts = player.get('return_attempts', 0)
        return_yards = player.get('return_yards', 0)
        return_tds = player.get('return_tds', 0)
        
        if return_attempts > 0:
            yards_per_return = return_yards / return_attempts
            
            # Determine expected return average by type
            return_type = player.get('return_type', 'kickoff')  # kickoff or punt
            if return_type == 'punt':
                expected_average = 8.0  # Punt returns
                yards_value = (yards_per_return - expected_average) * return_attempts * 0.2
            else:  # kickoff
                expected_average = 22.0  # Kickoff returns  
                yards_value = (yards_per_return - expected_average) * return_attempts * 0.15
                
            # TD bonus
            td_value = return_tds * 14.0  # Each return TD worth ~14 runs
            
            return_value = (yards_value + td_value) * self.st_weights['returns']
        else:
            return_value = 0.0
            
        # Coverage value
        coverage_snaps = player.get('coverage_snaps', 0)
        st_tackles = player.get('st_tackles', 0)
        
        if coverage_snaps > 0:
            # Good coverage players make tackles on ~20% of coverage snaps
            tackle_rate = st_tackles / coverage_snaps
            expected_tackle_rate = 0.15
            
            tackle_value = (tackle_rate - expected_tackle_rate) * coverage_snaps * 1.5
            coverage_value = tackle_value * self.st_weights['coverage']
        else:
            coverage_value = 0.0
            
        specialist_value = return_value + coverage_value
        
        return specialist_value
    
    def _calculate_st_context_adjustment(self, player: pd.Series) -> float:
        """Calculate context adjustments for special teams players."""
        
        # Weather impact (more important for K/P)
        position = player.get('position', 'UNKNOWN')
        weather_games = player.get('bad_weather_games', 0)
        total_games = player.get('games_played', 16)
        
        if total_games > 0:
            weather_rate = weather_games / total_games
            if position in ['K', 'P'] and weather_rate > 0.3:  # Played in bad weather often
                weather_bonus = 2.0
            else:
                weather_bonus = 0.0
        else:
            weather_bonus = 0.0
            
        # Dome vs outdoor stadium
        dome_games = player.get('dome_games', 0)
        if total_games > 0:
            dome_rate = dome_games / total_games
            if position in ['K', 'P'] and dome_rate < 0.3:  # Mostly outdoor
                outdoor_bonus = 1.0
            else:
                outdoor_bonus = 0.0
        else:
            outdoor_bonus = 0.0
            
        # Clutch situations (late game, close score)
        clutch_attempts = player.get('clutch_attempts', 0)
        clutch_success = player.get('clutch_success', 0)
        
        if clutch_attempts > 0 and position == 'K':
            clutch_rate = clutch_success / clutch_attempts
            # Clutch bonus for performing under pressure
            clutch_bonus = (clutch_rate - 0.75) * clutch_attempts * 2.0
        else:
            clutch_bonus = 0.0
            
        return weather_bonus + outdoor_bonus + clutch_bonus