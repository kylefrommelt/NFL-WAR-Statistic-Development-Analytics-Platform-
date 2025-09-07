# NFL WAR (Wins Above Replacement)

A comprehensive analytical framework for measuring NFL player value using Wins Above Replacement methodology adapted from baseball.

## Project Overview

This project aims to create a robust, position-specific WAR metric for NFL players that accounts for the unique characteristics of football:

- **Team Sport Complexity**: Football is more team-dependent than baseball
- **Multiple Units**: Offense, defense, and special teams require different approaches
- **Situational Context**: Down, distance, field position, and game state significantly impact value
- **Sample Size**: Fewer games (17 vs 162) requires careful statistical handling

## Core Methodology

### Baseball WAR Foundation
- **Replacement Level**: ~29.4% winning percentage (equivalent to ~5-12 record)
- **Run Environment**: Convert player contributions to runs, then runs to wins
- **Components**: Offense + Defense + Positional Adjustment + Replacement Level

### NFL Adaptations
- **Position Groups**: QB, RB, WR, TE, OL, DL, LB, DB, K, P, LS
- **Unit Separation**: Offensive, Defensive, and Special Teams WAR calculated separately
- **Context Weighting**: Leverage based on down/distance, score differential, time remaining
- **Team Adjustments**: Account for supporting cast quality

## Project Structure

```
/
├── data/                    # Data collection and storage
├── models/                  # WAR calculation algorithms
├── analysis/                # Research and validation
├── visualization/           # Charts and dashboards
├── tests/                   # Unit and integration tests
└── docs/                    # Documentation and methodology
```

## Key Components

### 1. Position-Specific Metrics
- **QB**: EPA, Completion % over expected, Pressure rate impact
- **Skill Players**: Yards after contact, Target separation, Route running
- **Linemen**: Pass/run blocking grades, Pressure rates allowed/generated
- **Defense**: Coverage metrics, Tackling efficiency, Pass rush productivity

### 2. Replacement Level Calculation
- Based on readily available players (practice squad, street free agents)
- Position-specific replacement thresholds
- Adjusted for playing time and opportunity

### 3. Context Integration
- **Game Situation**: Win probability added, Leverage index
- **Field Position**: Starting field position impact
- **Opponent Strength**: Strength of schedule adjustments

## Getting Started

See `/docs/methodology.md` for detailed calculation explanations and `/data/README.md` for data requirements.

## License

MIT License - see LICENSE file for details.