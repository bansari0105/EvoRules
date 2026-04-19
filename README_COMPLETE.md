# 🎮 EVORULES - The Adaptive Grid Game

## An AI-Driven Evolving Maze with Reinforcement Learning

---

## 🎯 What is EVORULES?

**EVORULES** is a complete, production-ready game system where:

- 🗺️ **Every maze is unique** - Procedurally generated each time
- 🤖 **Rules evolve based on your play** - AI adapts difficulty in real-time
- ⚡ **Three game modes** - Classic, AI vs Player, Chaos
- 🧠 **Machine learning powers adaptation** - DQN reinforcement learning
- 🏆 **Challenge scales with skill** - Always appropriately difficult
- 🎨 **Pure Python implementation** - Clean, modular, well-tested

---

## ⚡ Quick Start (2 minutes)

### 1. Install Dependencies
```bash
pip install numpy>=1.21.0
```

### 2. Play the Game
```bash
python game_engine.py
```

### 3. Controls
- **W/A/S/D** - Move
- **H** - Get hint
- **Q** - Quit

That's it! Start playing immediately.

---

## 🚀 Main Features

### 🎮 Three Game Modes

**Classic Mode** ⚡
- Evolving maze each game
- Rules adapt to your performance
- Difficulty auto-adjusts
- Best for learning the game

**AI vs Player** 🤖
- Race against AI
- Same maze, different strategies
- AI uses optimal pathfinding
- See how you compare

**Chaos Mode** 🌪️
- Rules change every 20 moves
- Extreme difficulty
- For experienced players
- Maximum challenge

### 🗺️ Procedural Mazes
- **Always solvable** - Guaranteed path to exit
- **Always unique** - No two games are identical
- **Size configurable** - 5x5 to 20x20
- **Difficulty levels** - Easy, Medium, Hard
- **Algorithm** - Randomized DFS generation

### 🤖 AI & Learning
- **Deep Q-Network** - Learns optimal rule configurations
- **10 Rule Actions** - Different game difficulty setups
- **Adaptive Rules** - Move costs, penalties, failures
- **Dynamic Difficulty** - Auto-scales based on performance
- **Persistent Learning** - Model saves between games

### 💡 Smart Hints
- **BFS Pathfinding** - Optimal path calculation
- **Distance Estimation** - Shows moves to exit
- **Direction Guidance** - Visual hint indicators
- **Always Available** - Press H anytime for help

---

## 📊 System Architecture

```
Core Game Engine (game_engine.py)
    ├── Game Mechanics (game/)
    │   ├── grid.py          → Maze generation
    │   ├── player.py        → Player tracking
    │   └── rules.py         → Adaptive rules
    ├── Pathfinding (hints/)
    │   └── hint_engine.py   → BFS algorithm
    └── AI Learning (rl/)
        ├── agent.py         → DQN agent
        ├── state.py         → State representation
        └── reward.py        → Reward functions
```

---

## 📁 File Structure

```
EVORULES/
├── 🎮 game_engine.py       (Main entry point)
├── 🎮 main.py              (Alternative entry point)
├── 📦 game/                (Game mechanics)
│   ├── __init__.py
│   ├── grid.py
│   ├── player.py
│   └── rules.py
├── 💡 hints/               (Pathfinding)
│   ├── __init__.py
│   └── hint_engine.py
├── 🤖 rl/                  (AI & Learning)
│   ├── __init__.py
│   ├── agent.py
│   ├── state.py
│   └── reward.py
├── 🧪 test_game.py         (20 tests, 100% pass)
├── 🎲 demo.py              (8 interactive demos)
├── 📖 EVORULES_GUIDE.md    (Complete guide)
├── 📖 IMPLEMENTATION_SUMMARY.md (What was built)
└── 📖 README.md            (This file)
```

---

## 🧪 Testing & Quality

### Run All Tests
```bash
python test_game.py

# Output:
# Ran 20 tests in 0.007s
# OK ✅
```

### Test Coverage
- ✅ Maze generation & solvability
- ✅ Player tracking & behavior
- ✅ Rule engine & adaptation
- ✅ Pathfinding algorithms
- ✅ RL agent & learning
- ✅ Game state representation
- ✅ Integration tests

---

## 🎲 Interactive Demos

Learn the system through interactive examples:

```bash
python demo.py
```

Choose from 8 demonstrations:
1. Procedural Maze Generation
2. Player System & Tracking
3. Adaptive Rule Engine
4. Pathfinding & Hints
5. RL Agent Features
6. Game State Representation
7. Reward System
8. Complete Game Session

---

## 🤖 How AI Learning Works

### The Adaptation Loop

```
1. Player Plays
   └─→ Makes moves, uses energy, navigates maze

2. AI Observes
   └─→ Tracks behavior: path entropy, backtracks, 
       efficiency ratio, completion time

3. AI Learns
   └─→ Calculates reward based on outcome
   └─→ Updates Q-values using Q-learning
   └─→ Stores experience in memory

4. AI Adapts
   └─→ Next game: selects rule configuration
   └─→ Increases difficulty if player excels
   └─→ Decreases difficulty if player struggles

5. Repeat
   └─→ Game gets progressively tailored to YOU
```

### Reward Formula
```
reward = success_bonus          +
         efficiency_bonus       +
         path_quality_bonus     +
         engagement_bonus       -
         penalties
```

Examples:
- ✅ Win (20 moves, 30 energy): **+150 reward**
- ✅ Win (50 moves, 80 energy): **+20 reward**
- ❌ Lose (40 moves, backtrack): **-45 reward**

---

## 📈 Game Statistics

After each game, you see:
```
📊 GAME STATISTICS
==================================================
Result: 🎉 VICTORY
Moves: 18
Energy Used: 35/100
Time: 45.3s
Backtracks: 2
==================================================
```

The AI uses these metrics to adjust future rules.

---

## 🎯 Difficulty Levels

| Level | Maze Density | Cost Multiplier | Penalties | Failure % |
|-------|-------------|-----------------|-----------|-----------|
| Easy  | 15% walls   | 1x              | None      | 0%        |
| Medium| 25% walls   | 1-2x            | Moderate  | 5%        |
| Hard  | 40% walls   | 2-3x            | High      | 15%       |

---

## 🎮 Gameplay Example

```
🎮 EVORULES - THE ADAPTIVE GRID GAME
==================================================
SELECT GAME MODE:
1. Classic Mode (evolving maze)
2. AI vs Player (race mode)
3. Chaos Mode (frequent rule changes)

Choose mode (1-3) [default: 1]: 1

⚡ SELECT DIFFICULTY:
1. Easy
2. Medium
3. Hard

Choose difficulty (1-3) [default: 2]: 2

Enable RL-based adaptive rules? (y/n) [default: y]: y

Grid size (default 10): 10

✅ Generated medium maze (10x10)
✅ Exit is reachable! Optimal path: 18 moves
📋 Current Rules:
Base costs: ↑1 ↓1 ←1 →1

========================================
P . . . . . . . . .    (P = Player)
. # # . # . # # . .    (# = Wall)
. . . . . . . # . .    (. = Open path)
# . # # # . . # . .    (E = Exit)
...

👉 Your move: w

✅ Energy cost: 1

[Game continues...]

🎉 YOU WIN! You reached the exit!
==================================================
📊 GAME STATISTICS
==================================================
Result: 🎉 VICTORY
Moves: 17
Energy Used: 32/100
Time: 48.2s
Backtracks: 1
==================================================

🤖 RL Reward: +145.23
Game statistics saved for learning...

🔄 Play again? (y/n): y
```

---

## 💻 Code Example

Play a game programmatically:

```python
from game_engine import GameEngine, GameMode

# Create game
game = GameEngine(
    mode=GameMode.CLASSIC,
    use_rl=True,
    difficulty='medium',
    grid_size=10
)

# Initial setup
game.initialize_game()

# Run game loop
result = game.game_loop()

# Result contains:
# {
#     'success': True/False,
#     'energy_used': int,
#     'moves_taken': int,
#     'time_taken': float,
#     'mode': str
# }
```

---

## 🔧 Configuration

### Game Parameters
```python
grid_size = 10              # Default maze size
initial_energy = 100        # Starting energy per game
rule_change_interval = 20   # Chaos mode: moves before rule change
```

### RL Parameters
```python
learning_rate = 0.001       # How fast AI learns
gamma = 0.95               # Future reward importance
epsilon = 1.0              # Exploration rate (1.0 = max exploration)
```

### Difficulty Presets
```python
'easy'   → 15% walls, 1x costs, 0% failure
'medium' → 25% walls, 1-2x costs, 5% failure
'hard'   → 40% walls, 2-3x costs, 15% failure
```

---

## 📚 Documentation

### Comprehensive Guides
1. **EVORULES_GUIDE.md** - Complete reference (2000+ words)
   - Architecture overview
   - Component documentation
   - Code examples
   - Troubleshooting

2. **IMPLEMENTATION_SUMMARY.md** - What was built
   - Feature checklist
   - Testing results
   - Technical stack
   - Extension guide

3. **README.md** - This file
   - Quick start
   - Feature overview
   - Basic examples

---

## 🚀 Advanced Features

### Procedural Maze Generation
```python
from game import generate_maze

# Generate a random 10x10 hard maze
grid, start, exit = generate_maze(
    size=10,
    difficulty='hard',
    seed=None  # None = random, int = reproducible
)
# Guaranteed: always solvable, unique layout
```

### Player Behavior Analysis
```python
player.get_state_features()
# Returns: {
#     'position': (row, col),
#     'energy_ratio': 0.0-1.0,
#     'path_entropy': 0.0-1.0,
#     'backtrack_ratio': 0.0-1.0,
#     'repeat_ratio': 0.0-1.0,
#     'total_moves': int,
#     'avg_decision_time': float
# }
```

### RL Agent Actions
```python
action = agent.get_action(state_vector)
# Returns: 0-9 (selects one of 10 rule configs)

rule_params = agent.get_rule_parameters(action)
# Returns: {
#     'move_costs': {...},
#     'penalties': {...},
#     'special_rules': {...}
# }
```

---

## 🎓 What You'll Learn

This project demonstrates:
- ✅ **Reinforcement Learning** - Q-learning, exploration vs exploitation
- ✅ **Game Design** - Difficulty curves, player engagement
- ✅ **Algorithms** - BFS/DFS, procedural generation
- ✅ **Software Architecture** - Modular design, separation of concerns
- ✅ **Testing** - Unit tests, integration tests
- ✅ **Performance** - Optimized algorithms, efficient data structures

---

## 🐛 Troubleshooting

### Game won't start
```bash
# Solution 1: Check Python version
python --version  # Should be 3.7+

# Solution 2: Install dependencies
pip install numpy

# Solution 3: Run from project directory
cd E:\EvoRules
python game_engine.py
```

### Import errors
```python
# Error: ModuleNotFoundError: No module named 'game'
# Solution: Ensure __init__.py exists in all directories
# Check: game/__init__.py, hints/__init__.py, rl/__init__.py
```

### RL Model not loading
```
"⚠️ No saved model found at rl/model.json"
→ Normal on first run
→ Model will be created and saved automatically
```

---

## 🔮 Future Enhancements

Potential additions:
- [ ] GUI with Pygame (visual rendering)
- [ ] Web interface (Flask + React)
- [ ] Multiplayer mode (network play)
- [ ] Leaderboards (compete globally)
- [ ] Custom maze editor
- [ ] Advanced neural networks (CNN)
- [ ] Mobile app version
- [ ] Sound & music system
- [ ] Achievement system
- [ ] Tournament mode

---

## 📊 Project Statistics

```
┌──────────────────────────────────────┐
│        EVORULES BY THE NUMBERS       │
├──────────────────────────────────────┤
│ Lines of Code:      2000+            │
│ Modules:            7 core           │
│ Classes:            15+              │
│ Functions:          100+             │
│ Test Cases:         20 (100% pass)   │
│ Game Modes:         3 unique         │
│ RL Actions:         10 configs       │
│ State Dimensions:   18 features      │
│ Difficulty Levels:  3 (easy-hard)    │
│ Grid Sizes:         5x5 to 20x20     │
└──────────────────────────────────────┘
```

---

## 🎉 Ready to Play?

### Start with Tutorial
```bash
python demo.py          # See all features in action
```

### Quick Game
```bash
python game_engine.py   # Play one game interactively
```

### Run Tests
```bash
python test_game.py     # Verify everything works
```

---

## 💡 Key Insights

### Why This Game Is Special
1. **Never the same twice** - Procedural generation ensures variety
2. **Adapts to YOU** - AI learns your playing style
3. **Always fair** - Difficulty scales with your skill
4. **Educational** - Learn ML concepts through gameplay
5. **Complete** - Production-quality code with tests

### What Makes It Innovative
- ✨ **Procedural Content** meets **Machine Learning**
- ✨ **Single-player** challenge with **AI competition**
- ✨ **Dynamic rules** that **evolve in real-time**
- ✨ **Measurable learning** through **game statistics**

---

## 📖 Learn More

**Complete Documentation**: See `EVORULES_GUIDE.md`
**Implementation Details**: See `IMPLEMENTATION_SUMMARY.md`
**Code Examples**: Run `demo.py`
**Run Tests**: `python test_game.py`

---

## 🏆 Credits

Inspired by:
- DeepMind's DQN research
- Modern game design principles
- Educational AI projects
- Classic maze algorithms

---

## 📝 License

This project is provided for educational and entertainment purposes.

---

## 🎮 Have Fun!

```
    ╔═══════════════════════════════════╗
    ║    🎮 EVORULES IS READY TO PLAY 🎮║
    ║                                   ║
    ║   python game_engine.py           ║
    ║                                   ║
    ║  Challenge the evolving game!     ║
    ║  Watch it learn from your play!   ║
    ║  Reach for the exit... if you can ║
    ╚═══════════════════════════════════╝
```

**Version**: 1.0 Complete
**Last Updated**: April 2026
**Status**: ✅ Fully Tested & Ready

---

**Enjoy EVORULES!** 🚀

