"""
NFL WAR Demonstration Script

This script demonstrates the NFL WAR calculation system with sample data,
showing how to calculate WAR for different positions and performance levels.
"""

import sys
import os
import pandas as pd
import numpy as np

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.offensive_war import OffensiveWAR
from data.sample_data import NFLDataGenerator


def demonstrate_qb_war():
    """Demonstrate WAR calculation for quarterbacks of different skill levels."""
    print("=" * 60)
    print("NFL WAR DEMONSTRATION: QUARTERBACKS")
    print("=" * 60)
    
    generator = NFLDataGenerator()
    calculator = OffensiveWAR()
    
    # Generate QBs of different performance levels
    performance_levels = ["elite", "average", "poor"]
    qb_names = ["Aaron Rodgers", "Derek Carr", "Backup QB"]
    
    for i, (level, name) in enumerate(zip(performance_levels, qb_names)):
        print(f"\n{i+1}. {level.upper()} QB PERFORMANCE ({name})")
        print("-" * 40)
        
        # Generate sample data
        qb_data = generator.generate_qb_data(level)
        qb_data['player_name'] = name
        qb_df = pd.DataFrame([qb_data])
        
        # Calculate WAR
        war_components = calculator.calculate_war(qb_df)
        
        # Generate report
        report = calculator.generate_war_report(war_components, name, "QB")
        print(report)
        
        # Show key input metrics
        print(f"\nKey Input Metrics:")
        print(f"  Dropbacks: {qb_data['dropbacks']:,}")
        print(f"  Passing EPA: {qb_data['passing_epa']:+.1f}")
        print(f"  EPA per Dropback: {qb_data['passing_epa']/max(qb_data['dropbacks'], 1):+.3f}")
        print(f"  Completion %: {qb_data['completion_pct']:.1f}%")
        print(f"  CPOE: {qb_data['cpoe']:+.1f}")


def demonstrate_skill_position_war():
    """Demonstrate WAR calculation for skill position players."""
    print("\n\n" + "=" * 60)
    print("NFL WAR DEMONSTRATION: SKILL POSITIONS")
    print("=" * 60)
    
    generator = NFLDataGenerator()
    calculator = OffensiveWAR()
    
    # Generate different skill position players
    positions_and_names = [
        ("elite", "RB", "Christian McCaffrey"),
        ("average", "WR", "Average Receiver"), 
        ("poor", "RB", "Backup RB")
    ]
    
    for i, (level, position, name) in enumerate(positions_and_names):
        print(f"\n{i+1}. {level.upper()} {position} PERFORMANCE ({name})")
        print("-" * 40)
        
        # Generate appropriate sample data
        if position == "RB":
            player_data = generator.generate_rb_data(level)
        else:  # WR
            player_data = generator.generate_wr_data(level)
            
        player_data['player_name'] = name
        player_df = pd.DataFrame([player_data])
        
        # Calculate WAR
        war_components = calculator.calculate_war(player_df)
        
        # Generate report
        report = calculator.generate_war_report(war_components, name, position)
        print(report)


def demonstrate_war_comparison():
    """Show side-by-side WAR comparison across positions."""
    print("\n\n" + "=" * 60)
    print("NFL WAR COMPARISON: MULTIPLE POSITIONS")
    print("=" * 60)
    
    generator = NFLDataGenerator()
    calculator = OffensiveWAR()
    
    # Create a comparison dataset
    comparison_players = []
    
    # Elite players at different positions
    elite_qb = generator.generate_qb_data("elite")
    elite_qb.update({'player_name': 'Elite QB', 'position': 'QB'})
    comparison_players.append(elite_qb)
    
    elite_rb = generator.generate_rb_data("elite")
    elite_rb.update({'player_name': 'Elite RB', 'position': 'RB'})
    comparison_players.append(elite_rb)
    
    elite_wr = generator.generate_wr_data("elite")
    elite_wr.update({'player_name': 'Elite WR', 'position': 'WR'})
    comparison_players.append(elite_wr)
    
    # Calculate WAR for all players
    results = []
    for player_data in comparison_players:
        player_df = pd.DataFrame([player_data])
        war_components = calculator.calculate_war(player_df)
        
        results.append({
            'Player': player_data['player_name'],
            'Position': player_data['position'],
            'WAR': war_components.total_war,
            'Offensive_Value': war_components.offensive_value,
            'Positional_Adj': war_components.positional_adjustment,
            'Replacement': war_components.replacement_level,
            'Snaps': player_data['snaps_played'],
            'Confidence': war_components.confidence_level
        })
    
    # Display comparison table
    comparison_df = pd.DataFrame(results)
    comparison_df = comparison_df.sort_values('WAR', ascending=False)
    
    print("\nWAR COMPARISON TABLE:")
    print("-" * 80)
    print(f"{'Player':<15} {'Pos':<4} {'WAR':<6} {'Off_Val':<8} {'Pos_Adj':<8} {'Repl':<6} {'Snaps':<6} {'Conf':<6}")
    print("-" * 80)
    
    for _, row in comparison_df.iterrows():
        print(f"{row['Player']:<15} {row['Position']:<4} {row['WAR']:>5.2f} "
              f"{row['Offensive_Value']:>7.1f} {row['Positional_Adj']:>7.1f} "
              f"{row['Replacement']:>5.1f} {row['Snaps']:>5.0f} {row['Confidence']:<6}")
    
    print("-" * 80)
    print("\nKey Insights:")
    print("• QB position receives highest positional adjustment (+15 runs)")
    print("• RB position receives negative adjustment (-5 runs) due to replaceability")
    print("• Elite performance can overcome positional disadvantages")
    print("• WAR accounts for playing time (snaps) in all calculations")


def demonstrate_methodology_explanation():
    """Explain the key concepts behind NFL WAR."""
    print("\n\n" + "=" * 60)
    print("NFL WAR METHODOLOGY EXPLANATION")
    print("=" * 60)
    
    print("""
KEY CONCEPTS:

1. WINS ABOVE REPLACEMENT (WAR)
   • Measures how many wins a player adds vs. a replacement-level player
   • Replacement level = readily available talent (practice squad, street FAs)
   • Expressed in wins, making it easy to understand player value

2. POSITION-SPECIFIC CALCULATIONS
   • QB: Passing EPA, rushing EPA, accuracy (CPOE), pressure performance
   • RB: Rushing EPA, receiving EPA, yards after contact, broken tackles
   • WR/TE: Receiving EPA, separation, contested catches, route running
   • OL: Pass protection, run blocking, pressure rates allowed

3. POSITIONAL ADJUSTMENTS
   • Account for position scarcity and importance
   • QB (+15 runs): Hardest to replace, highest impact
   • RB (-5 runs): Most replaceable position
   • Adjustments based on historical position value analysis

4. CONTEXT MATTERS
   • Game situation (leading/trailing affects difficulty)
   • Opponent strength (harder defenses = bonus)
   • Supporting cast quality (poor support = bonus)
   • Leverage situations weighted more heavily

5. CONVERSION TO WINS
   • ~23.5 points per win in NFL (historically validated)
   • All value ultimately expressed in team wins added
   • Allows comparison across positions and eras

6. CONFIDENCE LEVELS
   • Sample size matters for reliability
   • High confidence: Full season of significant snaps
   • Medium confidence: 8+ games with meaningful role
   • Low confidence: Small sample size warnings

INTERPRETATION GUIDE:
• 6+ WAR: MVP-level season
• 4-6 WAR: All-Pro caliber
• 2-4 WAR: Above average starter
• 0-2 WAR: Average to below average
• Negative WAR: Below replacement level
""")


def main():
    """Run the complete NFL WAR demonstration."""
    print("🏈 NFL WINS ABOVE REPLACEMENT (WAR) SYSTEM DEMONSTRATION 🏈")
    
    try:
        # Run all demonstrations
        demonstrate_methodology_explanation()
        demonstrate_qb_war()
        demonstrate_skill_position_war()
        demonstrate_war_comparison()
        
        print("\n\n" + "=" * 60)
        print("DEMONSTRATION COMPLETE")
        print("=" * 60)
        print("""
This demonstration showed:
✓ WAR calculations for multiple positions
✓ Performance level impact on WAR
✓ Positional adjustment effects
✓ Sample size confidence levels
✓ Cross-position comparisons

Next steps:
• Implement defensive and special teams WAR
• Add real NFL data integration
• Build validation against team wins
• Create interactive dashboards
• Develop historical player comparisons

For full methodology details, see docs/methodology.md
        """)
        
    except Exception as e:
        print(f"Error during demonstration: {e}")
        print("Please ensure all modules are properly installed and accessible.")


if __name__ == "__main__":
    main()