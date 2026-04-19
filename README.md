EVORULES/
│
├── 📄 main.py                    # Main game entry point
├── 📄 test_game.py               # Comprehensive test suite
├── 📄 demo.py                    # Interactive demonstrations
├── 📄 requirements.txt           # Python dependencies
├── 🔧 start_game.sh              # Quick start script
│
├── 📖 README.md                  # Project overview
├── 📖 SETUP_GUIDE.md             # Installation & usage guide
├── 📖 ARCHITECTURE.md            # System design document
├── 📖 PROJECT_SUMMARY.md         # Complete summary
│
├── 📁 game/                      # Core game package
│   ├── __init__.py               # Package initialization
│   ├── grid.py                   # 10×10 maze layout
│   ├── player.py                 # Player state & tracking
│   └── rules.py                  # Adaptive rules system
│
├── 📁 hints/                     # Pathfinding package
│   ├── __init__.py               # Package initialization
│   └── hint_engine.py            # BFS algorithm
│
└── 📁 rl/                        # RL components package
    ├── __init__.py               # Package initialization
    ├── agent.py                  # DQN agent
    ├── state.py                  # State representation
    └── reward.py                 # Reward function