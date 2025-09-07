"""
Simple NFL WAR Demo - Shows core functionality without complex formatting
"""

import pandas as pd
from models.offensive_war import OffensiveWAR
from data.sample_data import NFLDataGenerator

def main():
    print("NFL WAR Demo Starting...")
    
    # Create sample data
    generator = NFLDataGenerator()
    calculator = OffensiveWAR()
    
    # Test QB
    qb_data = generator.generate_qb_data("elite")
    qb_data['player_name'] = "Test Elite QB"
    qb_df = pd.DataFrame([qb_data])
    
    qb_war = calculator.calculate_war(qb_df)
    print(f"Elite QB WAR: {qb_war.total_war:.2f}")
    print(f"  Offensive Value: {qb_war.offensive_value:.1f}")
    print(f"  Positional Adj: {qb_war.positional_adjustment:.1f}")
    print(f"  Replacement: {qb_war.replacement_level:.1f}")
    
    # Test RB
    rb_data = generator.generate_rb_data("average")
    rb_data['player_name'] = "Test Average RB"
    rb_df = pd.DataFrame([rb_data])
    
    rb_war = calculator.calculate_war(rb_df)
    print(f"Average RB WAR: {rb_war.total_war:.2f}")
    print(f"  Offensive Value: {rb_war.offensive_value:.1f}")
    print(f"  Positional Adj: {rb_war.positional_adjustment:.1f}")
    print(f"  Replacement: {rb_war.replacement_level:.1f}")
    
    print("Demo complete! NFL WAR system is working.")

if __name__ == "__main__":
    main()