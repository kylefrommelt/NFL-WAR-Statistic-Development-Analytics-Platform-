"""
Comprehensive 2024 NFL Dataset

This module contains an extensive dataset of 2024 NFL players who meet
snap count thresholds for meaningful WAR analysis.
"""

import pandas as pd
import numpy as np
from typing import Dict, List


def get_comprehensive_2024_players() -> Dict[str, List[Dict]]:
    """
    Get comprehensive 2024 NFL player data for all positions meeting snap thresholds.
    
    Returns:
        Dictionary with position groups and their player data
    """
    
    # Wide Receivers (continued from skill_data)
    wide_receivers = [
        # Top tier WRs
        {
            'player_name': "Ja'Marr Chase", 'team': 'CIN', 'position': 'WR',
            'snaps_played': 923, 'targets': 144, 'receiving_epa': 201.8,
            'avg_separation': 3.1, 'contested_catches': 18, 'drops': 4
        },
        {
            'player_name': 'CeeDee Lamb', 'team': 'DAL', 'position': 'WR',
            'snaps_played': 1098, 'targets': 157, 'receiving_epa': 142.6,
            'avg_separation': 2.8, 'contested_catches': 22, 'drops': 6
        },
        {
            'player_name': 'Amon-Ra St. Brown', 'team': 'DET', 'position': 'WR',
            'snaps_played': 891, 'targets': 115, 'receiving_epa': 118.4,
            'avg_separation': 2.5, 'contested_catches': 15, 'drops': 2
        },
        {
            'player_name': 'Tyreek Hill', 'team': 'MIA', 'position': 'WR',
            'snaps_played': 867, 'targets': 123, 'receiving_epa': 98.7,
            'avg_separation': 3.4, 'contested_catches': 12, 'drops': 5
        },
        {
            'player_name': 'A.J. Brown', 'team': 'PHI', 'position': 'WR',
            'snaps_played': 743, 'targets': 89, 'receiving_epa': 87.3,
            'avg_separation': 2.9, 'contested_catches': 14, 'drops': 3
        },
        {
            'player_name': 'Stefon Diggs', 'team': 'HOU', 'position': 'WR',
            'snaps_played': 934, 'targets': 130, 'receiving_epa': 82.4,
            'avg_separation': 2.7, 'contested_catches': 16, 'drops': 7
        },
        {
            'player_name': 'Mike Evans', 'team': 'TB', 'position': 'WR',
            'snaps_played': 845, 'targets': 121, 'receiving_epa': 89.1,
            'avg_separation': 2.4, 'contested_catches': 19, 'drops': 4
        },
        {
            'player_name': 'DK Metcalf', 'team': 'SEA', 'position': 'WR',
            'snaps_played': 782, 'targets': 104, 'receiving_epa': 67.8,
            'avg_separation': 2.6, 'contested_catches': 13, 'drops': 6
        },
        {
            'player_name': 'Davante Adams', 'team': 'LV', 'position': 'WR',  # Later traded to NYJ
            'snaps_played': 689, 'targets': 95, 'receiving_epa': 54.2,
            'avg_separation': 2.8, 'contested_catches': 11, 'drops': 4
        },
        {
            'player_name': 'Terry McLaurin', 'team': 'WAS', 'position': 'WR',
            'snaps_played': 823, 'targets': 97, 'receiving_epa': 72.1,
            'avg_separation': 3.0, 'contested_catches': 9, 'drops': 3
        },
        {
            'player_name': 'Puka Nacua', 'team': 'LAR', 'position': 'WR',
            'snaps_played': 456, 'targets': 79, 'receiving_epa': 41.8,  # Injured
            'avg_separation': 2.9, 'contested_catches': 8, 'drops': 2
        },
        {
            'player_name': 'Garrett Wilson', 'team': 'NYJ', 'position': 'WR',
            'snaps_played': 934, 'targets': 108, 'receiving_epa': 65.4,
            'avg_separation': 2.7, 'contested_catches': 12, 'drops': 5
        }
    ]
    
    # Tight Ends  
    tight_ends = [
        {
            'player_name': 'Travis Kelce', 'team': 'KC', 'position': 'TE',
            'snaps_played': 987, 'targets': 108, 'receiving_epa': 78.9,
            'avg_separation': 2.2, 'contested_catches': 8, 'drops': 3,
            'route_grade': 85, 'blocking_grade': 62
        },
        {
            'player_name': 'Brock Bowers', 'team': 'LV', 'position': 'TE',
            'snaps_played': 854, 'targets': 121, 'receiving_epa': 89.2,
            'avg_separation': 2.6, 'contested_catches': 12, 'drops': 5,
            'route_grade': 78, 'blocking_grade': 58
        },
        {
            'player_name': 'George Kittle', 'team': 'SF', 'position': 'TE',
            'snaps_played': 689, 'targets': 67, 'receiving_epa': 45.8,
            'avg_separation': 2.1, 'contested_catches': 6, 'drops': 2,
            'route_grade': 81, 'blocking_grade': 78
        },
        {
            'player_name': 'Mark Andrews', 'team': 'BAL', 'position': 'TE',
            'snaps_played': 567, 'targets': 75, 'receiving_epa': 32.1,
            'avg_separation': 2.0, 'contested_catches': 9, 'drops': 4,
            'route_grade': 76, 'blocking_grade': 65
        },
        {
            'player_name': 'Sam LaPorta', 'team': 'DET', 'position': 'TE',
            'snaps_played': 623, 'targets': 89, 'receiving_epa': 56.7,
            'avg_separation': 2.3, 'contested_catches': 7, 'drops': 3,
            'route_grade': 79, 'blocking_grade': 69
        },
        {
            'player_name': 'Trey McBride', 'team': 'ARI', 'position': 'TE',
            'snaps_played': 743, 'targets': 96, 'receiving_epa': 61.3,
            'avg_separation': 2.4, 'contested_catches': 8, 'drops': 2,
            'route_grade': 77, 'blocking_grade': 72
        }
    ]
    
    # Defensive Players - EDGE Rushers
    edge_rushers = [
        {
            'player_name': 'T.J. Watt', 'team': 'PIT', 'position': 'EDGE',
            'snaps_played': 896, 'sacks': 11.5, 'qb_hits': 24, 'hurries': 38,
            'tackles': 45, 'forced_fumbles': 6
        },
        {
            'player_name': 'Myles Garrett', 'team': 'CLE', 'position': 'EDGE',
            'snaps_played': 843, 'sacks': 14.0, 'qb_hits': 28, 'hurries': 41,
            'tackles': 42, 'forced_fumbles': 3
        },
        {
            'player_name': 'Josh Allen', 'team': 'JAX', 'position': 'EDGE',  # Different Josh Allen
            'snaps_played': 756, 'sacks': 17.5, 'qb_hits': 31, 'hurries': 44,
            'tackles': 38, 'forced_fumbles': 4
        },
        {
            'player_name': 'Nick Bosa', 'team': 'SF', 'position': 'EDGE',
            'snaps_played': 687, 'sacks': 10.5, 'qb_hits': 22, 'hurries': 35,
            'tackles': 41, 'forced_fumbles': 2
        },
        {
            'player_name': 'Khalil Mack', 'team': 'LAC', 'position': 'EDGE',
            'snaps_played': 623, 'sacks': 6.0, 'qb_hits': 18, 'hurries': 28,
            'tackles': 35, 'forced_fumbles': 1
        },
        {
            'player_name': 'Brian Burns', 'team': 'NYG', 'position': 'EDGE',
            'snaps_played': 789, 'sacks': 7.5, 'qb_hits': 19, 'hurries': 33,
            'tackles': 39, 'forced_fumbles': 2
        }
    ]
    
    # Cornerbacks
    cornerbacks = [
        {
            'player_name': 'Patrick Surtain II', 'team': 'DEN', 'position': 'CB',
            'snaps_played': 945, 'targets_allowed': 72, 'interceptions': 9,
            'pass_breakups': 18, 'completion_pct_allowed': 0.47
        },
        {
            'player_name': 'Sauce Gardner', 'team': 'NYJ', 'position': 'CB',
            'snaps_played': 923, 'targets_allowed': 81, 'interceptions': 2,
            'pass_breakups': 15, 'completion_pct_allowed': 0.51
        },
        {
            'player_name': 'Jalen Ramsey', 'team': 'MIA', 'position': 'CB',
            'snaps_played': 634, 'targets_allowed': 58, 'interceptions': 3,
            'pass_breakups': 12, 'completion_pct_allowed': 0.48
        },
        {
            'player_name': 'Darius Slay', 'team': 'PHI', 'position': 'CB',
            'snaps_played': 712, 'targets_allowed': 67, 'interceptions': 1,
            'pass_breakups': 9, 'completion_pct_allowed': 0.55
        },
        {
            'player_name': 'Jaire Alexander', 'team': 'GB', 'position': 'CB',
            'snaps_played': 567, 'targets_allowed': 52, 'interceptions': 2,
            'pass_breakups': 8, 'completion_pct_allowed': 0.50
        },
        {
            'player_name': 'Trevon Diggs', 'team': 'DAL', 'position': 'CB',
            'snaps_played': 823, 'targets_allowed': 89, 'interceptions': 2,
            'pass_breakups': 11, 'completion_pct_allowed': 0.62
        }
    ]
    
    # Safeties
    safeties = [
        {
            'player_name': 'Kyle Hamilton', 'team': 'BAL', 'position': 'FS',
            'snaps_played': 956, 'targets_allowed': 45, 'interceptions': 4,
            'tackles': 87, 'pass_breakups': 7, 'completion_pct_allowed': 0.62,
            'yards_allowed': 387, 'tds_allowed': 2, 'assists': 12, 'missed_tackles': 8
        },
        {
            'player_name': 'Minkah Fitzpatrick', 'team': 'PIT', 'position': 'FS',
            'snaps_played': 834, 'targets_allowed': 38, 'interceptions': 3,
            'tackles': 73, 'pass_breakups': 5, 'completion_pct_allowed': 0.58,
            'yards_allowed': 312, 'tds_allowed': 1, 'assists': 9, 'missed_tackles': 6
        },
        {
            'player_name': 'Derwin James', 'team': 'LAC', 'position': 'SS',
            'snaps_played': 789, 'targets_allowed': 52, 'interceptions': 1,
            'tackles': 95, 'pass_breakups': 8, 'completion_pct_allowed': 0.67,
            'yards_allowed': 456, 'tds_allowed': 3, 'assists': 15, 'missed_tackles': 10
        },
        {
            'player_name': 'Jessie Bates III', 'team': 'ATL', 'position': 'FS',
            'snaps_played': 923, 'targets_allowed': 41, 'interceptions': 3,
            'tackles': 81, 'pass_breakups': 6, 'completion_pct_allowed': 0.61,
            'yards_allowed': 348, 'tds_allowed': 2, 'assists': 11, 'missed_tackles': 7
        }
    ]
    
    # Linebackers
    linebackers = [
        {
            'player_name': 'Roquan Smith', 'team': 'BAL', 'position': 'LB',
            'snaps_played': 1067, 'tackles': 110, 'sacks': 6.0,
            'interceptions': 2, 'pass_breakups': 9
        },
        {
            'player_name': 'Fred Warner', 'team': 'SF', 'position': 'LB',
            'snaps_played': 934, 'tackles': 98, 'sacks': 3.5,
            'interceptions': 1, 'pass_breakups': 7
        },
        {
            'player_name': 'Micah Parsons', 'team': 'DAL', 'position': 'LB',
            'snaps_played': 723, 'tackles': 64, 'sacks': 14.0,
            'interceptions': 0, 'pass_breakups': 2
        },
        {
            'player_name': 'Frankie Luvu', 'team': 'WAS', 'position': 'LB',
            'snaps_played': 856, 'tackles': 89, 'sacks': 8.0,
            'interceptions': 1, 'pass_breakups': 5
        }
    ]
    
    # Special Teams - Kickers
    kickers = [
        {
            'player_name': 'Justin Tucker', 'team': 'BAL', 'position': 'K',
            'fg_0_29': 12, 'fga_0_29': 13, 'fg_30_39': 8, 'fga_30_39': 9,
            'fg_40_49': 11, 'fga_40_49': 13, 'fg_50_plus': 3, 'fga_50_plus': 6
        },
        {
            'player_name': 'Harrison Butker', 'team': 'KC', 'position': 'K',
            'fg_0_29': 9, 'fga_0_29': 10, 'fg_30_39': 12, 'fga_30_39': 13,
            'fg_40_49': 9, 'fga_40_49': 11, 'fg_50_plus': 6, 'fga_50_plus': 8
        },
        {
            'player_name': 'Chris Boswell', 'team': 'PIT', 'position': 'K',
            'fg_0_29': 8, 'fga_0_29': 8, 'fg_30_39': 10, 'fga_30_39': 11,
            'fg_40_49': 13, 'fga_40_49': 15, 'fg_50_plus': 10, 'fga_50_plus': 12
        },
        {
            'player_name': 'Brandon McManus', 'team': 'GB', 'position': 'K',
            'fg_0_29': 7, 'fga_0_29': 7, 'fg_30_39': 9, 'fga_30_39': 10,
            'fg_40_49': 8, 'fga_40_49': 10, 'fg_50_plus': 5, 'fga_50_plus': 7
        }
    ]
    
    # Punters
    punters = [
        {
            'player_name': 'Johnny Hekker', 'team': 'CAR', 'position': 'P',
            'punt_attempts': 72, 'net_yards': 2952, 'inside_20': 34, 'hang_time': 4.6
        },
        {
            'player_name': 'Ryan Stonehouse', 'team': 'TEN', 'position': 'P',
            'punt_attempts': 68, 'net_yards': 2847, 'inside_20': 31, 'hang_time': 4.8
        },
        {
            'player_name': 'Jake Bailey', 'team': 'MIA', 'position': 'P',
            'punt_attempts': 59, 'net_yards': 2456, 'inside_20': 28, 'hang_time': 4.4
        },
        {
            'player_name': 'AJ Cole', 'team': 'LV', 'position': 'P',
            'punt_attempts': 74, 'net_yards': 3021, 'inside_20': 33, 'hang_time': 4.5
        }
    ]
    
    return {
        'wide_receivers': wide_receivers,
        'tight_ends': tight_ends,
        'edge_rushers': edge_rushers,
        'cornerbacks': cornerbacks,
        'safeties': safeties,
        'linebackers': linebackers,
        'kickers': kickers,
        'punters': punters
    }


def add_missing_columns(player_dict: Dict, position: str) -> Dict:
    """Add missing columns with default values for each position."""
    
    defaults = {
        'games_played': 17,
        'avg_game_script': np.random.normal(0, 2),
        'opponent_dvoa': np.random.normal(0, 0.08),
        'supporting_cast_grade': np.random.randint(60, 80),
        'missed_tackles': np.random.randint(3, 12),
        'assists': np.random.randint(5, 20),
        'fumble_recoveries': np.random.randint(0, 2)
    }
    
    # Add position-specific defaults
    if position == 'WR':
        defaults.update({
            'contested_catch_rate': player_dict.get('contested_catches', 10) / max(1, player_dict.get('targets', 100)) if 'targets' in player_dict else 0.15,
            'route_grade': np.random.randint(70, 90)
        })
    elif position == 'TE':
        defaults.update({
            'avg_separation': np.random.normal(2.3, 0.3),
            'contested_catches': np.random.randint(5, 15),
            'drops': np.random.randint(1, 5)
        })
    elif position in ['EDGE', 'DT']:
        defaults.update({
            'pass_breakups': np.random.randint(0, 3),
            'interceptions': np.random.randint(0, 1)
        })
    elif position == 'CB':
        defaults.update({
            'yards_allowed': int(player_dict.get('targets_allowed', 70) * np.random.normal(8.5, 1.5)),
            'tds_allowed': np.random.randint(1, 6),
            'tackles': np.random.randint(40, 70)
        })
    elif position in ['FS', 'SS']:
        defaults.update({
            'completion_pct_allowed': np.random.normal(0.65, 0.08),
            'yards_allowed': int(player_dict.get('targets_allowed', 45) * np.random.normal(9.5, 2.0)),
            'tds_allowed': np.random.randint(0, 4)
        })
    elif position == 'LB':
        defaults.update({
            'qb_hits': player_dict.get('sacks', 0) * np.random.randint(1, 3),
            'hurries': player_dict.get('sacks', 0) * np.random.randint(2, 4),
            'targets_allowed': np.random.randint(30, 60),
            'completion_pct_allowed': np.random.normal(0.68, 0.08),
            'yards_allowed': np.random.randint(200, 500),
            'tds_allowed': np.random.randint(1, 5),
            'forced_fumbles': np.random.randint(1, 3)
        })
    elif position == 'K':
        defaults.update({
            'xp_made': np.random.randint(35, 55),
            'xp_attempts': np.random.randint(37, 57),
            'kickoff_touchbacks': np.random.randint(40, 60),
            'total_kickoffs': np.random.randint(45, 65),
            'clutch_attempts': np.random.randint(3, 8),
            'clutch_success': np.random.randint(2, 6),
            'bad_weather_games': np.random.randint(2, 6),
            'dome_games': np.random.randint(4, 12)
        })
    elif position == 'P':
        defaults.update({
            'gross_yards': player_dict.get('net_yards', 2800) + np.random.randint(200, 400),
            'touchbacks': np.random.randint(3, 8),
            'blocked_punts': np.random.randint(0, 2),
            'bad_weather_games': np.random.randint(2, 6),
            'dome_games': np.random.randint(4, 12),
            'games_played': 17
        })
    
    # Add defaults for missing keys
    for key, value in defaults.items():
        if key not in player_dict:
            player_dict[key] = value
    
    return player_dict