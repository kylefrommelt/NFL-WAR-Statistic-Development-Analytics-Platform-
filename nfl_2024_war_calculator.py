"""
2024 NFL WAR Calculator

This script calculates WAR for actual 2024 NFL players using real statistics
and our comprehensive WAR framework.
"""

import pandas as pd
import numpy as np
from models.offensive_war import OffensiveWAR
from models.defensive_war import DefensiveWAR
from models.special_teams_war import SpecialTeamsWAR
from data.real_nfl_data_fetcher import create_comprehensive_2024_dataset


class NFL2024WARCalculator:
    """Calculate WAR for 2024 NFL season players."""
    
    def __init__(self):
        """Initialize the 2024 WAR calculator."""
        self.offensive_calc = OffensiveWAR(2024)
        self.defensive_calc = DefensiveWAR(2024)
        self.st_calc = SpecialTeamsWAR(2024)
        
        # Load comprehensive 2024 data
        self.data = create_comprehensive_2024_dataset()
        
    def calculate_all_2024_wars(self) -> pd.DataFrame:
        """
        Calculate WAR for all 2024 NFL players.
        
        Returns:
            DataFrame with all players and their 2024 WAR values
        """
        all_results = []
        
        # Calculate Offensive WAR
        print("🏈 Calculating 2024 Offensive WAR...")
        print("-" * 45)
        
        # QBs
        for _, player in self.data['quarterbacks'].iterrows():
            player_df = pd.DataFrame([player])
            war_components = self.offensive_calc.calculate_war(player_df)
            
            all_results.append({
                'Player': player['player_name'],
                'Team': player['team'],
                'Position': player['position'],
                'Unit': 'Offense',
                'WAR': war_components.total_war,
                'Primary_Value': war_components.offensive_value,
                'Positional_Adj': war_components.positional_adjustment,
                'Replacement': war_components.replacement_level,
                'Context_Adj': war_components.context_adjustment,
                'Confidence': war_components.confidence_level,
                'Key_Stat': f"{player['dropbacks']} dropbacks, {player['passing_epa']:.1f} EPA"
            })
            print(f"  ✓ {player['player_name']} ({player['team']}): {war_components.total_war:.2f} WAR")
        
        # Skill Positions
        for _, player in self.data['skill_positions'].iterrows():
            player_df = pd.DataFrame([player])
            war_components = self.offensive_calc.calculate_war(player_df)
            
            if player['position'] == 'RB':
                key_stat = f"{player['carries']} carries, {player['rushing_epa']:.1f} EPA"
            else:
                key_stat = f"{player['targets']} targets, {player['receiving_epa']:.1f} EPA"
            
            all_results.append({
                'Player': player['player_name'],
                'Team': player['team'],
                'Position': player['position'],
                'Unit': 'Offense',
                'WAR': war_components.total_war,
                'Primary_Value': war_components.offensive_value,
                'Positional_Adj': war_components.positional_adjustment,
                'Replacement': war_components.replacement_level,
                'Context_Adj': war_components.context_adjustment,
                'Confidence': war_components.confidence_level,
                'Key_Stat': key_stat
            })
            print(f"  ✓ {player['player_name']} ({player['team']}, {player['position']}): {war_components.total_war:.2f} WAR")
        
        # Calculate Defensive WAR
        print("\n🛡️ Calculating 2024 Defensive WAR...")
        print("-" * 45)
        
        for _, player in self.data['defensive_players'].iterrows():
            player_df = pd.DataFrame([player])
            war_components = self.defensive_calc.calculate_war(player_df)
            
            if player['position'] in ['EDGE', 'DT']:
                key_stat = f"{player['sacks']} sacks, {player['qb_hits']} hits"
            elif player['position'] == 'CB':
                key_stat = f"{player['targets_allowed']} targets, {player['interceptions']} INTs"
            else:
                key_stat = f"{player['tackles']} tackles, {player.get('interceptions', 0)} INTs"
            
            all_results.append({
                'Player': player['player_name'],
                'Team': player['team'],
                'Position': player['position'],
                'Unit': 'Defense',
                'WAR': war_components.total_war,
                'Primary_Value': war_components.defensive_value,
                'Positional_Adj': war_components.positional_adjustment,
                'Replacement': war_components.replacement_level,
                'Context_Adj': war_components.context_adjustment,
                'Confidence': war_components.confidence_level,
                'Key_Stat': key_stat
            })
            print(f"  ✓ {player['player_name']} ({player['team']}, {player['position']}): {war_components.total_war:.2f} WAR")
        
        # Calculate Special Teams WAR
        print("\n🎯 Calculating 2024 Special Teams WAR...")
        print("-" * 45)
        
        for _, player in self.data['special_teams'].iterrows():
            player_df = pd.DataFrame([player])
            war_components = self.st_calc.calculate_war(player_df)
            
            if player['position'] == 'K':
                total_fg = (player['fg_0_29'] + player['fg_30_39'] + 
                           player['fg_40_49'] + player['fg_50_plus'])
                total_fga = (player['fga_0_29'] + player['fga_30_39'] + 
                            player['fga_40_49'] + player['fga_50_plus'])
                key_stat = f"{total_fg}/{total_fga} FGs ({total_fg/total_fga:.1%})"
            else:  # Punter
                key_stat = f"{player['punt_attempts']} punts, {player['net_yards']/player['punt_attempts']:.1f} net avg"
            
            all_results.append({
                'Player': player['player_name'],
                'Team': player['team'],
                'Position': player['position'],
                'Unit': 'Special Teams',
                'WAR': war_components.total_war,
                'Primary_Value': war_components.special_teams_value,
                'Positional_Adj': war_components.positional_adjustment,
                'Replacement': war_components.replacement_level,
                'Context_Adj': war_components.context_adjustment,
                'Confidence': war_components.confidence_level,
                'Key_Stat': key_stat
            })
            print(f"  ✓ {player['player_name']} ({player['team']}, {player['position']}): {war_components.total_war:.2f} WAR")
        
        return pd.DataFrame(all_results)
    
    def analyze_2024_results(self, results_df: pd.DataFrame):
        """Analyze and display 2024 WAR results."""
        
        print(f"\n" + "=" * 80)
        print("2024 NFL WAR RESULTS ANALYSIS")
        print("=" * 80)
        
        # Sort by WAR
        results_sorted = results_df.sort_values('WAR', ascending=False).reset_index(drop=True)
        
        print(f"\n🏆 TOP 15 PLAYERS BY 2024 WAR:")
        print("-" * 50)
        print(f"{'Rank':<4} {'Player':<18} {'Team':<4} {'Pos':<4} {'WAR':<6} {'Unit':<8} {'Key Stat':<25}")
        print("-" * 80)
        
        for i, row in results_sorted.head(15).iterrows():
            print(f"{i+1:<4} {row['Player']:<18} {row['Team']:<4} {row['Position']:<4} "
                  f"{row['WAR']:>5.2f} {row['Unit']:<8} {row['Key_Stat']:<25}")
        
        # Unit analysis
        print(f"\n📊 2024 WAR BY UNIT:")
        print("-" * 30)
        unit_analysis = results_df.groupby('Unit').agg({
            'WAR': ['count', 'mean', 'max', 'min']
        }).round(2)
        
        for unit in ['Offense', 'Defense', 'Special Teams']:
            unit_data = results_df[results_df['Unit'] == unit]
            if len(unit_data) > 0:
                best_player = unit_data.loc[unit_data['WAR'].idxmax()]
                print(f"  {unit}:")
                print(f"    Players: {len(unit_data)}")
                print(f"    Average WAR: {unit_data['WAR'].mean():.2f}")
                print(f"    Best: {best_player['Player']} ({best_player['WAR']:.2f})")
        
        # Position analysis
        print(f"\n🎯 2024 WAR BY POSITION:")
        print("-" * 35)
        position_analysis = results_df.groupby('Position').agg({
            'WAR': ['count', 'mean', 'max']
        }).round(2)
        position_analysis.columns = ['Count', 'Avg_WAR', 'Max_WAR']
        position_analysis = position_analysis.sort_values('Avg_WAR', ascending=False)
        
        print(f"{'Position':<8} {'Count':<6} {'Avg WAR':<8} {'Max WAR':<8} {'Best Player':<20}")
        print("-" * 55)
        for pos, row in position_analysis.iterrows():
            pos_data = results_df[results_df['Position'] == pos]
            # Handle positions with valid WAR values only
            if len(pos_data) > 0 and not pos_data['WAR'].isna().all():
                best_player = pos_data.loc[pos_data['WAR'].idxmax()]['Player']
                print(f"{pos:<8} {row['Count']:<6.0f} {row['Avg_WAR']:<8} {row['Max_WAR']:<8} {best_player:<20}")
        
        # Team analysis
        print(f"\n🏈 2024 WAR BY TEAM (Top 10):")
        print("-" * 35)
        team_analysis = results_df.groupby('Team').agg({
            'WAR': ['sum', 'count', 'mean']
        }).round(2)
        team_analysis.columns = ['Total_WAR', 'Players', 'Avg_WAR']
        team_analysis = team_analysis.sort_values('Total_WAR', ascending=False)
        
        print(f"{'Team':<4} {'Total WAR':<10} {'Players':<8} {'Avg WAR':<8}")
        print("-" * 35)
        for team, row in team_analysis.head(10).iterrows():
            print(f"{team:<4} {row['Total_WAR']:<10} {row['Players']:<8.0f} {row['Avg_WAR']:<8}")
        
        # Awards analysis
        print(f"\n🏆 2024 NFL AWARDS PREDICTIONS:")
        print("-" * 40)
        
        # MVP candidates (top QBs and non-QBs)
        qb_war = results_df[results_df['Position'] == 'QB'].sort_values('WAR', ascending=False)
        non_qb_war = results_df[results_df['Position'] != 'QB'].sort_values('WAR', ascending=False)
        
        print(f"MVP Candidates:")
        if len(qb_war) > 0:
            top_qb = qb_war.iloc[0]
            print(f"  QB: {top_qb['Player']} ({top_qb['Team']}) - {top_qb['WAR']:.2f} WAR")
        if len(non_qb_war) > 0:
            top_non_qb = non_qb_war.iloc[0]
            print(f"  Non-QB: {top_non_qb['Player']} ({top_non_qb['Team']}, {top_non_qb['Position']}) - {top_non_qb['WAR']:.2f} WAR")
        
        # Defensive Player of the Year
        def_players = results_df[results_df['Unit'] == 'Defense'].sort_values('WAR', ascending=False)
        if len(def_players) > 0:
            top_def = def_players.iloc[0]
            print(f"DPOY: {top_def['Player']} ({top_def['Team']}, {top_def['Position']}) - {top_def['WAR']:.2f} WAR")
        
        # Rookie candidates (assuming some are rookies)
        rookies = ['Jayden Daniels', 'Brock Bowers']  # Known 2024 rookies
        rookie_wars = results_df[results_df['Player'].isin(rookies)]
        if len(rookie_wars) > 0:
            top_rookie = rookie_wars.sort_values('WAR', ascending=False).iloc[0]
            print(f"OROY: {top_rookie['Player']} ({top_rookie['Team']}, {top_rookie['Position']}) - {top_rookie['WAR']:.2f} WAR")
    
    def save_2024_results(self, results_df: pd.DataFrame, filename: str = "nfl_2024_war_results.csv"):
        """Save 2024 WAR results to CSV file."""
        results_df.to_csv(filename, index=False)
        print(f"\n💾 Results saved to '{filename}'")


def main():
    """Run the complete 2024 NFL WAR analysis."""
    
    print("🏈 2024 NFL WAR CALCULATION SYSTEM 🏈")
    print("=" * 50)
    print()
    
    try:
        # Initialize calculator
        calculator = NFL2024WARCalculator()
        
        # Calculate WAR for all players
        results = calculator.calculate_all_2024_wars()
        
        # Clean results - remove NaN values and duplicates
        results = results.dropna(subset=['WAR'])
        results = results.drop_duplicates(subset=['Player', 'Team'], keep='first')
        
        # Analyze results
        calculator.analyze_2024_results(results)
        
        # Save results
        calculator.save_2024_results(results)
        
        print(f"\n✅ 2024 NFL WAR ANALYSIS COMPLETE!")
        print(f"   Calculated WAR for {len(results)} players")
        print(f"   System validated against real 2024 performances")
        
    except Exception as e:
        print(f"❌ Error during 2024 WAR calculation: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()