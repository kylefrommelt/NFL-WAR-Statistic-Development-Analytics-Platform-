"""
Sample Data Generator for NFL WAR Testing

This module generates realistic sample data for testing the NFL WAR calculations.
Includes representative statistics for all positions and various performance levels.
"""

import pandas as pd
import numpy as np
from typing import Dict, List


class NFLDataGenerator:
    """Generate sample NFL player data for testing WAR calculations."""
    
    def __init__(self, season: int = 2024):
        self.season = season
        self.position_groups = {
            'QB': ['QB'],
            'RB': ['RB'],
            'WR': ['WR'],
            'TE': ['TE'],
            'OL': ['LT', 'LG', 'C', 'RG', 'RT'],
            'DL': ['DE', 'DT'],
            'LB': ['LB', 'OLB', 'MLB'],
            'DB': ['CB', 'FS', 'SS'],
            'ST': ['K', 'P', 'LS']
        }
    
    def generate_qb_data(self, performance_level: str = "average") -> Dict:
        """Generate sample QB statistics."""
        base_stats = {
            'position': 'QB',
            'snaps_played': np.random.randint(400, 1100),
            'dropbacks': 0,
            'carries': 0,
            'passing_epa': 0.0,
            'rushing_epa': 0.0,
            'completion_pct': 0.0,
            'cpoe': 0.0,
            'pressure_epa': 0.0,
            'clean_pocket_epa': 0.0,
            'avg_game_script': 0.0,
            'opponent_dvoa': 0.0,
            'supporting_cast_grade': 65
        }
        
        # Scale stats based on snaps played
        snaps = base_stats['snaps_played']
        dropback_rate = 0.65  # ~65% of snaps are dropbacks
        base_stats['dropbacks'] = int(snaps * dropback_rate)
        base_stats['carries'] = max(0, int(snaps * 0.05 + np.random.randint(-10, 20)))
        
        if performance_level == "elite":
            base_stats.update({
                'passing_epa': np.random.normal(0.15, 0.03) * base_stats['dropbacks'],
                'rushing_epa': np.random.normal(0.08, 0.02) * base_stats['carries'],
                'completion_pct': np.random.normal(68.5, 2.0),
                'cpoe': np.random.normal(3.2, 0.8),
                'pressure_epa': np.random.normal(0.05, 0.02) * (base_stats['dropbacks'] * 0.25),
                'clean_pocket_epa': np.random.normal(0.18, 0.03) * (base_stats['dropbacks'] * 0.75)
            })
        elif performance_level == "poor":
            base_stats.update({
                'passing_epa': np.random.normal(-0.08, 0.03) * base_stats['dropbacks'],
                'rushing_epa': np.random.normal(-0.02, 0.02) * base_stats['carries'],
                'completion_pct': np.random.normal(58.2, 2.5),
                'cpoe': np.random.normal(-2.8, 0.8),
                'pressure_epa': np.random.normal(-0.15, 0.03) * (base_stats['dropbacks'] * 0.3),
                'clean_pocket_epa': np.random.normal(-0.05, 0.03) * (base_stats['dropbacks'] * 0.7)
            })
        else:  # average
            base_stats.update({
                'passing_epa': np.random.normal(0.02, 0.03) * base_stats['dropbacks'],
                'rushing_epa': np.random.normal(0.01, 0.02) * base_stats['carries'],
                'completion_pct': np.random.normal(63.8, 2.0),
                'cpoe': np.random.normal(0.1, 0.8),
                'pressure_epa': np.random.normal(-0.08, 0.02) * (base_stats['dropbacks'] * 0.25),
                'clean_pocket_epa': np.random.normal(0.06, 0.03) * (base_stats['dropbacks'] * 0.75)
            })
        
        # Add context variables
        base_stats['avg_game_script'] = np.random.normal(0, 4)
        base_stats['opponent_dvoa'] = np.random.normal(0, 0.15)
        
        return base_stats
    
    def generate_rb_data(self, performance_level: str = "average") -> Dict:
        """Generate sample RB statistics."""
        base_stats = {
            'position': 'RB',
            'snaps_played': np.random.randint(200, 800),
            'carries': 0,
            'targets': 0,
            'rushing_epa': 0.0,
            'receiving_epa': 0.0,
            'yac_over_expected': 0.0,
            'broken_tackles': 0,
            'pass_protection_grade': 0,
            'avg_game_script': 0.0,
            'opponent_dvoa': 0.0,
            'supporting_cast_grade': 65
        }
        
        snaps = base_stats['snaps_played']
        base_stats['carries'] = int(snaps * 0.4 + np.random.randint(-20, 40))
        base_stats['targets'] = int(snaps * 0.1 + np.random.randint(-10, 20))
        base_stats['broken_tackles'] = max(0, int(base_stats['carries'] * 0.08 + np.random.randint(-5, 15)))
        
        if performance_level == "elite":
            base_stats.update({
                'rushing_epa': np.random.normal(0.08, 0.02) * base_stats['carries'],
                'receiving_epa': np.random.normal(0.12, 0.03) * base_stats['targets'],
                'yac_over_expected': np.random.normal(25, 8),
                'pass_protection_grade': np.random.randint(75, 90)
            })
        elif performance_level == "poor":
            base_stats.update({
                'rushing_epa': np.random.normal(-0.05, 0.02) * base_stats['carries'],
                'receiving_epa': np.random.normal(-0.02, 0.03) * base_stats['targets'],
                'yac_over_expected': np.random.normal(-15, 6),
                'pass_protection_grade': np.random.randint(35, 55)
            })
        else:  # average
            base_stats.update({
                'rushing_epa': np.random.normal(0.01, 0.02) * base_stats['carries'],
                'receiving_epa': np.random.normal(0.05, 0.03) * base_stats['targets'],
                'yac_over_expected': np.random.normal(2, 8),
                'pass_protection_grade': np.random.randint(55, 75)
            })
        
        base_stats['avg_game_script'] = np.random.normal(0, 3)
        base_stats['opponent_dvoa'] = np.random.normal(0, 0.12)
        
        return base_stats
    
    def generate_wr_data(self, performance_level: str = "average") -> Dict:
        """Generate sample WR statistics."""
        base_stats = {
            'position': 'WR',
            'snaps_played': np.random.randint(300, 1000),
            'targets': 0,
            'receiving_epa': 0.0,
            'avg_separation': 0.0,
            'contested_catches': 0,
            'contested_catch_rate': 0.0,
            'drops': 0,
            'route_grade': 0,
            'avg_game_script': 0.0,
            'opponent_dvoa': 0.0,
            'supporting_cast_grade': 65
        }
        
        snaps = base_stats['snaps_played']
        base_stats['targets'] = int(snaps * 0.15 + np.random.randint(-15, 25))
        base_stats['contested_catches'] = max(0, int(base_stats['targets'] * 0.15 + np.random.randint(-3, 8)))
        base_stats['drops'] = max(0, int(base_stats['targets'] * 0.05 + np.random.randint(-2, 4)))
        
        if performance_level == "elite":
            base_stats.update({
                'receiving_epa': np.random.normal(0.15, 0.03) * base_stats['targets'],
                'avg_separation': np.random.normal(3.2, 0.3),
                'contested_catch_rate': np.random.normal(0.65, 0.08),
                'route_grade': np.random.randint(78, 92),
                'drops': max(0, int(base_stats['targets'] * 0.025 + np.random.randint(-1, 2)))
            })
        elif performance_level == "poor":
            base_stats.update({
                'receiving_epa': np.random.normal(-0.05, 0.03) * base_stats['targets'],
                'avg_separation': np.random.normal(2.1, 0.3),
                'contested_catch_rate': np.random.normal(0.35, 0.08),
                'route_grade': np.random.randint(45, 62),
                'drops': max(0, int(base_stats['targets'] * 0.08 + np.random.randint(-1, 3)))
            })
        else:  # average
            base_stats.update({
                'receiving_epa': np.random.normal(0.05, 0.03) * base_stats['targets'],
                'avg_separation': np.random.normal(2.6, 0.3),
                'contested_catch_rate': np.random.normal(0.50, 0.08),
                'route_grade': np.random.randint(58, 75)
            })
        
        base_stats['avg_game_script'] = np.random.normal(0, 3)
        base_stats['opponent_dvoa'] = np.random.normal(0, 0.10)
        
        return base_stats
    
    def generate_oline_data(self, position: str = "LT", performance_level: str = "average") -> Dict:
        """Generate sample offensive line statistics."""
        base_stats = {
            'position': position,
            'snaps_played': np.random.randint(600, 1100),
            'pressures_allowed': 0,
            'sacks_allowed': 0,
            'qb_hits_allowed': 0,
            'run_blocking_grade': 0,
            'false_starts': 0,
            'holds': 0,
            'penalties': 0,
            'penalty_yards': 0,
            'clean_games': 0,
            'games_played': 16,
            'avg_game_script': 0.0,
            'opponent_dvoa': 0.0,
            'supporting_cast_grade': 65
        }
        
        snaps = base_stats['snaps_played']
        pass_snaps = int(snaps * 0.6)
        
        if performance_level == "elite":
            base_stats.update({
                'pressures_allowed': max(0, int(pass_snaps * np.random.normal(0.035, 0.01))),
                'sacks_allowed': max(0, int(pass_snaps * np.random.normal(0.008, 0.003))),
                'qb_hits_allowed': max(0, int(pass_snaps * np.random.normal(0.015, 0.005))),
                'run_blocking_grade': np.random.randint(78, 92),
                'clean_games': np.random.randint(8, 13),
                'false_starts': np.random.randint(0, 3),
                'holds': np.random.randint(1, 4)
            })
        elif performance_level == "poor":
            base_stats.update({
                'pressures_allowed': max(0, int(pass_snaps * np.random.normal(0.085, 0.02))),
                'sacks_allowed': max(0, int(pass_snaps * np.random.normal(0.025, 0.008))),
                'qb_hits_allowed': max(0, int(pass_snaps * np.random.normal(0.035, 0.01))),
                'run_blocking_grade': np.random.randint(35, 55),
                'clean_games': np.random.randint(0, 4),
                'false_starts': np.random.randint(3, 8),
                'holds': np.random.randint(5, 12)
            })
        else:  # average
            base_stats.update({
                'pressures_allowed': max(0, int(pass_snaps * np.random.normal(0.060, 0.015))),
                'sacks_allowed': max(0, int(pass_snaps * np.random.normal(0.015, 0.005))),
                'qb_hits_allowed': max(0, int(pass_snaps * np.random.normal(0.025, 0.008))),
                'run_blocking_grade': np.random.randint(58, 75),
                'clean_games': np.random.randint(4, 8),
                'false_starts': np.random.randint(2, 6),
                'holds': np.random.randint(3, 8)
            })
        
        base_stats['penalties'] = base_stats['false_starts'] + base_stats['holds']
        base_stats['penalty_yards'] = base_stats['penalties'] * np.random.randint(8, 12)
        base_stats['avg_game_script'] = np.random.normal(0, 3)
        base_stats['opponent_dvoa'] = np.random.normal(0, 0.12)
        
        return base_stats
    
    def generate_defensive_data(self, position: str = "EDGE", performance_level: str = "average") -> Dict:
        """Generate sample defensive player statistics."""
        base_stats = {
            'position': position,
            'snaps_played': np.random.randint(400, 1000),
            'tackles': 0,
            'assists': 0,
            'missed_tackles': 0,
            'sacks': 0,
            'qb_hits': 0,
            'hurries': 0,
            'pass_breakups': 0,
            'interceptions': 0,
            'forced_fumbles': 0,
            'fumble_recoveries': 0,
            'targets_allowed': 0,
            'completion_pct_allowed': 0.0,
            'yards_allowed': 0,
            'tds_allowed': 0,
            'avg_game_script': 0.0,
            'opponent_offense_dvoa': 0.0,
            'defensive_unit_grade': 65
        }
        
        snaps = base_stats['snaps_played']
        
        # Position-specific generation
        if position in ['EDGE', 'DE']:
            if performance_level == "elite":
                base_stats.update({
                    'tackles': np.random.randint(45, 65),
                    'assists': np.random.randint(15, 25),
                    'missed_tackles': np.random.randint(3, 8),
                    'sacks': np.random.randint(10, 18),
                    'qb_hits': np.random.randint(18, 30),
                    'hurries': np.random.randint(25, 45),
                    'forced_fumbles': np.random.randint(2, 5)
                })
            elif performance_level == "poor":
                base_stats.update({
                    'tackles': np.random.randint(25, 40),
                    'assists': np.random.randint(8, 15),
                    'missed_tackles': np.random.randint(8, 15),
                    'sacks': np.random.randint(2, 6),
                    'qb_hits': np.random.randint(5, 12),
                    'hurries': np.random.randint(8, 18),
                    'forced_fumbles': np.random.randint(0, 2)
                })
            else:  # average
                base_stats.update({
                    'tackles': np.random.randint(35, 50),
                    'assists': np.random.randint(12, 20),
                    'missed_tackles': np.random.randint(5, 12),
                    'sacks': np.random.randint(6, 10),
                    'qb_hits': np.random.randint(12, 20),
                    'hurries': np.random.randint(18, 30),
                    'forced_fumbles': np.random.randint(1, 3)
                })
                
        elif position in ['CB']:
            if performance_level == "elite":
                targets = np.random.randint(60, 90)
                base_stats.update({
                    'targets_allowed': targets,
                    'completion_pct_allowed': np.random.normal(0.52, 0.05),
                    'yards_allowed': int(targets * np.random.normal(7.5, 1.0)),
                    'tds_allowed': np.random.randint(0, 3),
                    'pass_breakups': np.random.randint(12, 20),
                    'interceptions': np.random.randint(3, 8),
                    'tackles': np.random.randint(45, 65),
                    'assists': np.random.randint(5, 12),
                    'missed_tackles': np.random.randint(8, 15)
                })
            elif performance_level == "poor":
                targets = np.random.randint(80, 120)
                base_stats.update({
                    'targets_allowed': targets,
                    'completion_pct_allowed': np.random.normal(0.68, 0.05),
                    'yards_allowed': int(targets * np.random.normal(10.5, 1.5)),
                    'tds_allowed': np.random.randint(5, 12),
                    'pass_breakups': np.random.randint(3, 8),
                    'interceptions': np.random.randint(0, 2),
                    'tackles': np.random.randint(35, 55),
                    'assists': np.random.randint(8, 15),
                    'missed_tackles': np.random.randint(12, 20)
                })
            else:  # average
                targets = np.random.randint(70, 100)
                base_stats.update({
                    'targets_allowed': targets,
                    'completion_pct_allowed': np.random.normal(0.60, 0.05),
                    'yards_allowed': int(targets * np.random.normal(8.8, 1.2)),
                    'tds_allowed': np.random.randint(2, 6),
                    'pass_breakups': np.random.randint(7, 14),
                    'interceptions': np.random.randint(1, 4),
                    'tackles': np.random.randint(40, 60),
                    'assists': np.random.randint(6, 12),
                    'missed_tackles': np.random.randint(6, 12)
                })
        
        base_stats['avg_game_script'] = np.random.normal(0, 3)
        base_stats['opponent_offense_dvoa'] = np.random.normal(0, 0.15)
        base_stats['fumble_recoveries'] = np.random.randint(0, 2)
        
        return base_stats
    
    def generate_special_teams_data(self, position: str = "K", performance_level: str = "average") -> Dict:
        """Generate sample special teams statistics."""
        base_stats = {
            'position': position,
            'games_played': 16,
            'bad_weather_games': np.random.randint(2, 6),
            'dome_games': np.random.randint(4, 12)
        }
        
        if position == 'K':
            base_stats.update({
                'fg_0_29': 0, 'fga_0_29': 0,
                'fg_30_39': 0, 'fga_30_39': 0,
                'fg_40_49': 0, 'fga_40_49': 0,
                'fg_50_plus': 0, 'fga_50_plus': 0,
                'xp_made': 0, 'xp_attempts': 0,
                'kickoff_touchbacks': 0, 'total_kickoffs': 0,
                'clutch_attempts': 0, 'clutch_success': 0
            })
            
            # Generate realistic FG attempts by distance
            base_stats['fga_0_29'] = np.random.randint(8, 15)
            base_stats['fga_30_39'] = np.random.randint(12, 20)
            base_stats['fga_40_49'] = np.random.randint(8, 16)
            base_stats['fga_50_plus'] = np.random.randint(3, 8)
            
            if performance_level == "elite":
                base_stats['fg_0_29'] = int(base_stats['fga_0_29'] * np.random.normal(0.97, 0.02))
                base_stats['fg_30_39'] = int(base_stats['fga_30_39'] * np.random.normal(0.95, 0.03))
                base_stats['fg_40_49'] = int(base_stats['fga_40_49'] * np.random.normal(0.88, 0.05))
                base_stats['fg_50_plus'] = int(base_stats['fga_50_plus'] * np.random.normal(0.75, 0.08))
            elif performance_level == "poor":
                base_stats['fg_0_29'] = int(base_stats['fga_0_29'] * np.random.normal(0.85, 0.05))
                base_stats['fg_30_39'] = int(base_stats['fga_30_39'] * np.random.normal(0.78, 0.08))
                base_stats['fg_40_49'] = int(base_stats['fga_40_49'] * np.random.normal(0.65, 0.10))
                base_stats['fg_50_plus'] = int(base_stats['fga_50_plus'] * np.random.normal(0.45, 0.12))
            else:  # average
                base_stats['fg_0_29'] = int(base_stats['fga_0_29'] * np.random.normal(0.93, 0.03))
                base_stats['fg_30_39'] = int(base_stats['fga_30_39'] * np.random.normal(0.87, 0.05))
                base_stats['fg_40_49'] = int(base_stats['fga_40_49'] * np.random.normal(0.78, 0.08))
                base_stats['fg_50_plus'] = int(base_stats['fga_50_plus'] * np.random.normal(0.62, 0.10))
            
            base_stats['xp_attempts'] = np.random.randint(35, 55)
            base_stats['xp_made'] = int(base_stats['xp_attempts'] * np.random.normal(0.95, 0.03))
            base_stats['total_kickoffs'] = np.random.randint(45, 75)
            base_stats['kickoff_touchbacks'] = int(base_stats['total_kickoffs'] * np.random.normal(0.70, 0.10))
            
        elif position == 'P':
            base_stats.update({
                'punt_attempts': np.random.randint(45, 75),
                'gross_yards': 0,
                'net_yards': 0,
                'inside_20': 0,
                'touchbacks': 0,
                'blocked_punts': 0,
                'hang_time': 0.0
            })
            
            attempts = base_stats['punt_attempts']
            if performance_level == "elite":
                base_stats['net_yards'] = int(attempts * np.random.normal(44.5, 2.0))
                base_stats['inside_20'] = int(attempts * np.random.normal(0.52, 0.05))
                base_stats['touchbacks'] = int(attempts * np.random.normal(0.06, 0.02))
                base_stats['hang_time'] = np.random.normal(4.8, 0.2)
            elif performance_level == "poor":
                base_stats['net_yards'] = int(attempts * np.random.normal(36.5, 2.5))
                base_stats['inside_20'] = int(attempts * np.random.normal(0.35, 0.08))
                base_stats['touchbacks'] = int(attempts * np.random.normal(0.15, 0.05))
                base_stats['hang_time'] = np.random.normal(4.1, 0.3)
            else:  # average
                base_stats['net_yards'] = int(attempts * np.random.normal(40.2, 2.0))
                base_stats['inside_20'] = int(attempts * np.random.normal(0.43, 0.06))
                base_stats['touchbacks'] = int(attempts * np.random.normal(0.10, 0.03))
                base_stats['hang_time'] = np.random.normal(4.5, 0.2)
            
            base_stats['gross_yards'] = base_stats['net_yards'] + np.random.randint(100, 200)
            base_stats['blocked_punts'] = np.random.randint(0, 2)
        
        return base_stats
    
    def generate_sample_dataset(self, num_players_per_position: int = 5) -> pd.DataFrame:
        """
        Generate a complete sample dataset with multiple players per position.
        
        Args:
            num_players_per_position: Number of sample players to generate per position
            
        Returns:
            DataFrame with sample player statistics
        """
        all_players = []
        player_id = 1
        
        # Generate QBs
        for i in range(num_players_per_position):
            performance = ["elite", "average", "poor"][i % 3]
            player_data = self.generate_qb_data(performance)
            player_data['player_id'] = f"QB_{player_id:03d}"
            player_data['player_name'] = f"Test QB {player_id}"
            all_players.append(player_data)
            player_id += 1
        
        # Generate RBs
        for i in range(num_players_per_position):
            performance = ["elite", "average", "poor"][i % 3]
            player_data = self.generate_rb_data(performance)
            player_data['player_id'] = f"RB_{player_id:03d}"
            player_data['player_name'] = f"Test RB {player_id}"
            all_players.append(player_data)
            player_id += 1
        
        # Generate WRs
        for i in range(num_players_per_position):
            performance = ["elite", "average", "poor"][i % 3]
            player_data = self.generate_wr_data(performance)
            player_data['player_id'] = f"WR_{player_id:03d}"
            player_data['player_name'] = f"Test WR {player_id}"
            all_players.append(player_data)
            player_id += 1
        
        return pd.DataFrame(all_players)


def create_sample_data():
    """Create and save sample data for testing."""
    generator = NFLDataGenerator()
    sample_df = generator.generate_sample_dataset(10)  # 10 players per position
    
    # Add some additional calculated fields
    sample_df['games_played'] = (sample_df['snaps_played'] / 65).round().astype(int)  # ~65 snaps per game
    sample_df['season'] = 2024
    
    return sample_df


if __name__ == "__main__":
    # Generate sample data for testing
    sample_data = create_sample_data()
    print("Generated sample data with shape:", sample_data.shape)
    print("\nSample players by position:")
    print(sample_data.groupby('position')['player_name'].count())
    
    # Show a few examples
    print("\nSample QB data:")
    qb_sample = sample_data[sample_data['position'] == 'QB'].iloc[0]
    for key, value in qb_sample.items():
        if key not in ['player_id', 'player_name']:
            print(f"  {key}: {value}")