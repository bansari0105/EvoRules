# 🎮 EVORULES - The Adaptive Grid Game

## 🎯 Overview

**EVORULES** is an AI-driven evolving maze game that dynamically adapts to player behavior using reinforcement learning. The game doesn't just present a static maze—it actively evolves the rules, difficulty, and mechanics in real-time based on how you play.

### Key Innovation
- **Procedurally Generated Mazes**: Every game has a unique, always-solvable maze
- **Evolving Rules**: Game rules change based on player performance via RL
- **AI Competition**: Play against a machine learning agent
- **Dynamic Difficulty**: Auto-adjusts challenge level to match your skill
- **Three Game Modes**: Classic, AI vs Player, and Chaos mode

---

## 🚀 Quick Start

### Installation
```bash
# Install dependencies
pip install -r requirements.txt
```

### Running the Game
```bash
# Play the game (interactive mode)
python game_engine.py

# Run tests
python test_game.py

# Run interactive demos
python demo.py
```

### Quick Commands
- **w/a/s/d** - Move up/left/down/right
- **h** - Get a hint
- **q** - Quit the game

---

## 🎮 Game Modes

### 1. **Classic Mode** ⚡
Experience the original EvoRules with:
- Procedurally generated maze
- Adaptive rule engine
- Dynamic difficulty adjustment
- BFS-based hints

### 2. **AI vs Player** 🤖
Race against an AI agent:
- Both play the same maze simultaneously
- AI uses optimal pathfinding (BFS)
- Player uses strategy and intuition
- Compare final statistics

### 3. **Chaos Mode** 🌪️
Extreme difficulty with:
- Frequent rule changes (every 20 moves)
- Random obstacle placement
- Escalating move costs
- High energy consumption

---

## 📊 System Architecture

```
EVORULES/
├── game/                    # Core game mechanics
│   ├── grid.py             # Maze generation (procedural)
│   ├── player.py           # Player state & tracking
│   └── rules.py            # Adaptive rule engine
├── hints/                   # Pathfinding system
│   └── hint_engine.py      # BFS algorithm
├── rl/                      # Reinforcement Learning
│   ├── agent.py            # DQN agent
│   ├── state.py            # State representation
│   └── reward.py           # Reward calculation
├── game_engine.py          # Main game loop
├── main.py                 # Entry point (legacy)
├── test_game.py            # Comprehensive test suite
└── demo.py                 # Interactive demos
```

---

## 🧩 Core Components

### 1. **Procedural Maze Generation** 🗺️
- **Algorithm**: Randomized DFS-based generation
- **Features**:
  - Configurable grid size (5-20)
  - Three difficulty levels (easy/medium/hard)
  - Always generates solvable mazes
  - Guaranteed path from start to exit

```python
from game import generate_maze

grid, start, exit_pos = generate_maze(
    size=10,
    difficulty='medium',
    seed=None  # Optional for reproducibility
)
```

### 2. **Player System** 👤
Tracks player behavior with:
- Position history
- Move patterns
- Energy consumption
- Backtracking detection
- Performance metrics

```python
from game import Player

player = Player(start_pos=(0,0), initial_energy=100)
player.move((1, 0), cost=1)  # Move down

# Extract behavior features for ML
features = player.get_state_features()
# Returns: entropy, decision_time, backtracks, etc.
```

### 3. **Adaptive Rule Engine** ⚙️
Dynamic rule system that evolves gameplay:
- **Move costs**: Variable per direction
- **Penalties**: Backtracking and repetitive moves
- **Probabilistic rules**: Random move failures
- **Dynamic obstacles**: Moving walls
- **Difficulty adjustment**: Real-time adaptation

```python
from game import HiddenRules

rules = HiddenRules(difficulty='medium')

# Apply RL-selected parameters
rules.apply_rl_parameters({
    'move_costs': {'right': 3},
    'backtrack_penalty': 2,
    'failure_probability': 0.1
})

# Adjust difficulty based on performance
rules.adjust_difficulty(performance_ratio=0.8)  # Good performance
```

### 4. **RL Agent** 🤖
Deep Q-Network agent that:
- Learns rule configurations from game outcomes
- Adapts game difficulty
- Optimizes player engagement
- Uses experience replay and epsilon-greedy exploration

```python
from rl import DQNAgent

agent = DQNAgent(state_dim=18, action_dim=10)

# Get action for current state
state_vector = game_state.get_state_vector()
action = agent.get_action(state_vector, mode='eval')

# Apply selected rule parameters
rules.apply_rl_parameters(agent.get_rule_parameters(action))
```

### 5. **Hint System** 💡
BFS pathfinding provides:
- Optimal next move suggestions
- Distance to exit
- Full path reconstruction
- Adaptive hints (not always optimal)

```python
from hints import get_hint, check_exit_reachable

hint_msg, next_move = get_hint(player.position)
reachable, optimal_distance = check_exit_reachable(start_pos)
```

### 6. **Reward System** 🏆
Calculates rewards based on:
- Success/failure
- Energy efficiency
- Path quality
- Play engagement metrics
- Rule effectiveness

---

## 📈 Game Statistics

Each game tracks:
```python
{
    'success': True/False,           # Won the game?
    'energy_used': int,              # Energy consumed
    'moves_taken': int,              # Total moves
    'time_taken': float,             # Wall clock time
    'mode': 'classic'|'ai_vs_player' # Game mode
}
```

---

## 🧪 Testing

### Run All Tests
```bash
python test_game.py
```

### Test Coverage
- ✅ Maze generation (solvability, difficulty)
- ✅ Player tracking (moves, energy, backtracks)
- ✅ Rule engine (costs, penalties, difficulty)
- ✅ Pathfinding (BFS, reachability)
- ✅ RL agent (actions, reward, learning)
- ✅ Game state (vectors, features)
- ✅ Integration tests

---

## 🎲 Interactive Demos

View all features with interactive demonstrations:
```bash
python demo.py
```

### Available Demos
1. Procedural Maze Generation
2. Player System & Tracking
3. Adaptive Rule Engine
4. Pathfinding & Hints
5. RL Agent
6. Game State Representation
7. Reward System
8. Complete Game Session

---

## 🎯 Difficulty Levels

| Level | Wall Density | Cost Multiplier | Penalties | Failure Chance |
|-------|-------------|-----------------|-----------|----------------|
| Easy  | 15%         | 1x              | None      | 0%             |
| Medium| 25%         | 1-2x            | Moderate  | 5%             |
| Hard  | 40%         | 2-3x            | High      | 15%            |

---

## 🤖 RL Agent Actions

The agent can select from 10 rule configurations:

1. **Standard** - Normal rules
2. **Expensive Right** - Right movement costs 3
3. **Anti-Spam** - Penalize repeated moves
4. **No Backtrack** - High penalty for backtracking
5. **Probabilistic** - 15% move failure chance
6. **Path Memory** - Increase failure for revisits
7. **Balanced** - Mixed penalties
8. **Hard Mode** - Multiple penalties combined
9. **Free Left** - 3 free left moves
10. **Adaptive** - Combined cost increases

---

## 📝 Performance Metrics

### Player Performance Calculation
```
performance_ratio = (moves_taken / optimal_moves) * 
                   (energy_ratio) * 
                   (1 - backtrack_ratio)
```

### Reward Formula
```
reward = success_bonus + efficiency_bonus + 
         path_quality_bonus + engagement_bonus - 
         penalties
```

---

## 🔧 Configuration

### Game Parameters
```python
# In game_engine.py
grid_size = 10              # Maze dimensions (5-20)
difficulty = 'medium'       # easy/medium/hard
initial_energy = 100        # Starting energy
rule_change_interval = 20   # Chaos mode (moves between changes)
```

### RL Parameters
```python
# In rl/agent.py
learning_rate = 0.001       # Gradient step size
gamma = 0.95               # Discount factor
epsilon = 1.0              # Exploration rate
batch_size = 32            # Experience replay batch
```

---

## 📚 Code Examples

### Playing a Game Programmatically
```python
from game_engine import GameEngine, GameMode

game = GameEngine(
    mode=GameMode.CLASSIC,
    use_rl=True,
    difficulty='medium',
    grid_size=10
)

game.initialize_game()
result = game.game_loop()
```

### Custom Rule Creation
```python
from game import HiddenRules

rules = HiddenRules(difficulty='hard')
rules.apply_rl_parameters({
    'move_costs': {'right': 4, 'down': 3},
    'repetitive_penalty': 3,
    'backtrack_penalty': 2,
    'failure_probability': 0.2
})
```

### Training the RL Agent
```python
from rl import DQNAgent, GameState

agent = DQNAgent(state_dim=18, action_dim=10)

# After each game
state = game_state.get_state_vector()
reward = calc_reward(game_result)
agent.remember(state, action, reward, next_state, done)
agent.replay()

# Save progress
agent.save_model('rl/model.json')
```

---

## 🐛 Troubleshooting

### Import Errors
```
from game import ... -> ImportError
```
**Solution**: Ensure all __init__.py files exist in package directories

### Maze Not Solvable
```
If maze generation fails solvability check
```
**Solution**: Generator automatically regenerates non-solvable mazes

### RL Model Not Loading
```
⚠️  No saved model found at rl/model.json
```
**Solution**: Normal on first run. Model will be trained and saved automatically.

---

## 📊 Project Statistics

- **Total Code**: ~2000+ lines
- **Test Coverage**: 30+ unit tests
- **Components**: 10+ modules
- **Game Modes**: 3 unique modes
- **RL Actions**: 10 distinct configurations

---

## 🔮 Future Enhancements

- [ ] GUI version using Pygame
- [ ] Web-based interface with Flask
- [ ] Advanced neural network architecture (CNN)
- [ ] Multiplayer mode
- [ ] Leaderboard system
- [ ] Custom maze editor
- [ ] Mobile version

---

## 📖 How to Read the Code

1. **Start with**: `game_engine.py` - Main entry point
2. **Understand**: `game/` modules - Core mechanics
3. **Explore**: `hints/` - Pathfinding system
4. **Learn**: `rl/` - AI components
5. **Test**: `test_game.py` - Comprehensive tests
6. **Practice**: `demo.py` - Interactive examples

---

## 🎓 Learning Resources

### Concepts Used
- **Reinforcement Learning**: Q-learning, epsilon-greedy exploration
- **Graph Algorithms**: BFS for pathfinding
- **Game Design**: Dynamic difficulty, adaptive rules
- **Python**: OOP, decorators, type hints

### Key Papers
- DQN: "Playing Atari with Deep Reinforcement Learning" (DeepMind)
- Procedural Generation: "Procedural Generation in Game Design" (Shaker et al.)

---

## 📄 License

This project is provided as-is for educational and entertainment purposes.

---

## 👨‍💻 Development Notes

### Code Style
- PEP 8 compliant
- Clear documentation with docstrings
- Type hints where applicable
- Meaningful variable names

### Best Practices
- Modular architecture (single responsibility principle)
- Comprehensive error handling
- Extensive testing
- Clean separation of concerns

---

## 🎉 Have Fun!

EVORULES is designed to be challenging, adaptive, and fair. The game learns from YOUR playstyle and adjusts rules accordingly. 

**Good luck, and enjoy the evolving challenge!**

---

**Last Updated**: April 2026
**Version**: 1.0 - Complete Implementation
