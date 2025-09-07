"""
Base WAR Calculator

This module provides the core framework for calculating NFL WAR,
implementing the fundamental methodology shared across all positions.
"""

import pandas as pd
import numpy as np
from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Union
from dataclasses import dataclass


@dataclass
class WARComponents:
    """Data class to hold individual WAR components for transparency"""
    offensive_value: float = 0.0
    defensive_value: float = 0.0
    special_teams_value: float = 0.0
    positional_adjustment: float = 0.0
    context_adjustment: float = 0.0
    replacement_level: float = 0.0
    total_war: float = 0.0
    confidence_level: str = "Medium"


class BaseWARCalculator(ABC):
    """
    Abstract base class for all NFL WAR calculations.
    
    Provides common functionality and enforces consistent methodology
    across all position-specific implementations.
    """
    
    # NFL-specific constants - FIXED FOR REALISTIC SCALE
    POINTS_PER_WIN = 180.0  # Runs per win for NFL (much higher than baseball)
    REPLACEMENT_WIN_PCT = 0.294  # Same as baseball - readily available talent
    GAMES_PER_SEASON = 17  # Current NFL season length
    TOTAL_LEAGUE_WAR = 570  # Total WAR distributed across ~2000 qualified players
    
    # Positional adjustments (runs per 17 games, based on position scarcity/value)
    POSITIONAL_ADJUSTMENTS = {
        'QB': 15.0,   # Most valuable, hardest to replace
        'LT': 8.0,    # Protect QB blindside
        'CB': 7.0,    # Cover elite receivers
        'EDGE': 6.0,  # Pass rush premium
        'C': 5.0,     # Anchor of offensive line
        'FS': 5.0,    # Defensive quarterback
        'WR': 4.0,    # Skill position
        'LB': 3.0,    # Versatile defenders
        'DT': 3.0,    # Anchor defensive line
        'RT': 3.0,    # Pass protection
        'G': 2.0,     # Run blocking specialists
        'TE': 0.0,    # League average value
        'SS': 0.0,    # Box safety
        'RB': -5.0,   # Most replaceable position
        'K': 1.0,     # Specialist position
        'P': 1.0,     # Field position impact
        'LS': 0.5     # Very specific role
    }
    
    def __init__(self, season: int = 2024):
        """
        Initialize base WAR calculator.
        
        Args:
            season: NFL season year for calculations
        """
        self.season = season
        self.league_averages = {}
        self.replacement_baselines = {}
        
    @abstractmethod
    def calculate_war(self, player_data: pd.DataFrame) -> WARComponents:
        """
        Calculate WAR for a specific player.
        
        Args:
            player_data: DataFrame with player statistics and context
            
        Returns:
            WARComponents object with detailed breakdown
        """
        pass
    
    def get_positional_adjustment(self, position: str, snaps_played: int) -> float:
        """
        Calculate positional adjustment based on position and playing time.
        
        Args:
            position: Player position (standardized)
            snaps_played: Number of snaps played
            
        Returns:
            Positional adjustment in runs
        """
        base_adjustment = self.POSITIONAL_ADJUSTMENTS.get(position, 0.0)
        # Pro-rate based on playing time (assume 1100 snaps = full season)
        full_season_snaps = 1100
        playing_time_factor = min(snaps_played / full_season_snaps, 1.0)
        
        return base_adjustment * playing_time_factor
    
    def calculate_replacement_runs(self, snaps_played: int, position: str) -> float:
        """
        Calculate replacement level runs based on playing time.
        
        Replacement level represents the value of a readily available player
        (practice squad, street free agent) at each position.
        
        Args:
            snaps_played: Number of snaps played
            position: Player position
            
        Returns:
            Replacement level runs
        """
        # Base replacement runs per snap (position-adjusted)
        replacement_multipliers = {
            'QB': 0.015,    # High impact per snap
            'WR': 0.008,    # Medium impact
            'RB': 0.006,    # Lower impact per snap
            'TE': 0.007,    # Moderate impact
            'LT': 0.012,    # High protection value
            'LG': 0.008,    # Medium O-line
            'C': 0.009,     # Slightly higher (calls protection)
            'RG': 0.008,    # Medium O-line
            'RT': 0.010,    # Pass protection
            'EDGE': 0.011,  # Pass rush value
            'DT': 0.009,    # Run stopping
            'LB': 0.008,    # Versatile
            'CB': 0.010,    # Coverage critical
            'FS': 0.009,    # Deep coverage
            'SS': 0.008,    # Box work
            'K': 0.020,     # Per attempt basis
            'P': 0.018,     # Per punt basis
            'LS': 0.005     # Specialized role
        }
        
        multiplier = replacement_multipliers.get(position, 0.008)
        return snaps_played * multiplier
    
    def convert_to_wins(self, total_runs: float) -> float:
        """
        Convert total runs above replacement to wins above replacement.
        
        Args:
            total_runs: Total runs above replacement
            
        Returns:
            Wins above replacement
        """
        return total_runs / self.POINTS_PER_WIN
    
    def calculate_confidence_level(self, snaps_played: int, position: str) -> str:
        """
        Determine confidence level in WAR calculation based on sample size.
        
        Args:
            snaps_played: Number of snaps played
            position: Player position
            
        Returns:
            Confidence level: "High", "Medium", or "Low"
        """
        # Position-specific minimum snap thresholds for reliable metrics
        thresholds = {
            'QB': {'high': 300, 'medium': 150},      # ~18 games, 9 games
            'RB': {'high': 200, 'medium': 100},      # Decent sample of carries
            'WR': {'high': 400, 'medium': 200},      # Route running sample
            'TE': {'high': 350, 'medium': 175},      # Blocking + receiving
            'LT': {'high': 600, 'medium': 300},      # O-line consistency
            'LG': {'high': 600, 'medium': 300},
            'C': {'high': 600, 'medium': 300},
            'RG': {'high': 600, 'medium': 300},
            'RT': {'high': 600, 'medium': 300},
            'EDGE': {'high': 400, 'medium': 200},    # Pass rush opportunities
            'DT': {'high': 400, 'medium': 200},      # Run stop opportunities
            'LB': {'high': 500, 'medium': 250},      # Coverage + run support
            'CB': {'high': 400, 'medium': 200},      # Target opportunities
            'FS': {'high': 450, 'medium': 225},      # Deep coverage
            'SS': {'high': 450, 'medium': 225},      # Box + coverage
            'K': {'high': 25, 'medium': 15},         # Field goal attempts
            'P': {'high': 40, 'medium': 25},         # Punt attempts
            'LS': {'high': 50, 'medium': 25}         # Special teams snaps
        }
        
        pos_thresholds = thresholds.get(position, {'high': 400, 'medium': 200})
        
        if snaps_played >= pos_thresholds['high']:
            return "High"
        elif snaps_played >= pos_thresholds['medium']:
            return "Medium"
        else:
            return "Low"
    
    def validate_war_components(self, components: WARComponents) -> bool:
        """
        Validate that WAR components are reasonable and internally consistent.
        
        Args:
            components: WARComponents object to validate
            
        Returns:
            True if components pass validation checks
        """
        # Basic sanity checks
        if abs(components.total_war) > 8:  # No player should be worth >8 WAR in 17-game season
            return False
            
        # Sum should equal total (within rounding)
        calculated_total = (
            components.offensive_value + 
            components.defensive_value + 
            components.special_teams_value + 
            components.positional_adjustment + 
            components.context_adjustment + 
            components.replacement_level
        )
        
        if abs(calculated_total - components.total_war) > 0.1:
            return False
            
        return True
    
    def generate_war_report(self, components: WARComponents, player_name: str, 
                           position: str) -> str:
        """
        Generate a human-readable WAR breakdown report.
        
        Args:
            components: WARComponents object
            player_name: Player name
            position: Player position
            
        Returns:
            Formatted WAR report string
        """
        report = f"\n=== WAR BREAKDOWN: {player_name} ({position}) ===\n"
        report += f"Total WAR: {components.total_war:.2f} ({components.confidence_level} Confidence)\n\n"
        
        report += "Component Breakdown:\n"
        if components.offensive_value != 0:
            report += f"  Offensive Value: {components.offensive_value:+.2f} runs\n"
        if components.defensive_value != 0:
            report += f"  Defensive Value: {components.defensive_value:+.2f} runs\n"
        if components.special_teams_value != 0:
            report += f"  Special Teams: {components.special_teams_value:+.2f} runs\n"
        
        report += f"  Positional Adj: {components.positional_adjustment:+.2f} runs\n"
        report += f"  Context Adj: {components.context_adjustment:+.2f} runs\n"
        report += f"  Replacement Level: {components.replacement_level:+.2f} runs\n"
        
        total_runs = (components.offensive_value + components.defensive_value + 
                     components.special_teams_value + components.positional_adjustment + 
                     components.context_adjustment + components.replacement_level)
        
        report += f"\nTotal Runs Above Replacement: {total_runs:+.2f}\n"
        report += f"Conversion Rate: {self.POINTS_PER_WIN:.1f} points per win\n"
        report += "=" * 50
        
        return report