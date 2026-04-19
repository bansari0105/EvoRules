# 🧪 EVORULES - Complete Testing Commands

## Quick Copy-Paste Commands

---

## ✅ Test 1: Run Unit Test Suite

```powershell
cd E:\EvoRules
python test_game.py
```

**Expected Output:**
```
Ran 20 tests in 0.007s
OK ✅
```

**What it tests:**
- Maze generation (4 tests)
- Player system (3 tests)
- Rules engine (5 tests)
- Hint system (2 tests)
- RL agent (3 tests)
- Game state (2 tests)
- Integration (1 test)

---

## ✅ Test 2: Run Interactive Demos

```powershell
cd E:\EvoRules
python demo.py
```

**What it shows:**
1. Procedural Maze Generation
2. Player System & Tracking
3. Adaptive Rule Engine
4. Pathfinding & Hints
5. RL Agent Features
6. Game State Representation
7. Reward System
8. Complete Game Session

**User interaction:** Choose demo number (1-8) and press Enter

---

## ✅ Test 3: Play Classic Mode

```powershell
cd E:\EvoRules
python game_engine.py
```

**Steps:**
1. Select mode: `1` (Classic)
2. Select difficulty: `2` (Medium)
3. Enable RL: `y` (yes)
4. Grid size: `10`
5. Play using: `w`, `a`, `s`, `d` to move
6. Press `h` for hints
7. Press `q` to quit

**What it tests:**
- Game loop execution
- Player movement
- Maze generation
- Rule application
- Energy tracking
- Statistics collection

---

## ✅ Test 4: Play AI vs Player Mode

```powershell
cd E:\EvoRules
python game_engine.py
```

**Steps:**
1. Select mode: `2` (AI vs Player)
2. Select difficulty: `2` (Medium)
3. Enable RL: `n` (no)
4. Grid size: `8`
5. Watch both agents compete

**What it tests:**
- Simultaneous multi-agent gameplay
- AI pathfinding (BFS)
- Human vs machine comparison
- Statistics comparison

---

## ✅ Test 5: Play Chaos Mode

```powershell
cd E:\EvoRules
python game_engine.py
```

**Steps:**
1. Select mode: `3` (Chaos)
2. Select difficulty: `3` (Hard)
3. Enable RL: `y`
4. Grid size: `10`
5. Play until rules change (every 20 moves)

**What it tests:**
- Frequent rule changes
- Extreme difficulty escalation
- Chaos mechanics
- Unpredictable gameplay

---

## ✅ Test 6: Test Different Difficulties

### Easy Mode
```powershell
python game_engine.py
# Select mode: 1, difficulty: 1, size: 10
```

### Medium Mode
```powershell
python game_engine.py
# Select mode: 1, difficulty: 2, size: 10
```

### Hard Mode
```powershell
python game_engine.py
# Select mode: 1, difficulty: 3, size: 10
```

**What it tests:**
- Difficulty scaling
- Wall density differences (15% → 25% → 40%)
- Cost multiplier effects
- Penalty system variations

---

## ✅ Test 7: Test Different Grid Sizes

```powershell
cd E:\EvoRules
python game_engine.py
# Select mode: 1, difficulty: 2
# Grid size: 5   (small)
# Grid size: 10  (medium)
# Grid size: 15  (large)
# Grid size: 20  (extra large)
```

**What it tests:**
- Scalability
- Performance at different sizes
- Maze solvability for all sizes
- Memory usage

---

## ✅ Test 8: Test Hint System

```powershell
python game_engine.py
# Start game (mode: 1, difficulty: 2)
# During gameplay: press 'h' multiple times
```

**What it tests:**
- BFS pathfinding accuracy
- Hint generation
- Distance calculation
- Direction guidance

---

## ✅ Test 9: Test with RL Disabled

```powershell
python game_engine.py
# Select mode: 1, difficulty: 2, RL: n
```

**What it tests:**
- Game works without RL adaptation
- Rules remain static
- Baseline functionality

---

## ✅ Test 10: Test with RL Enabled

```powershell
python game_engine.py
# Select mode: 1, difficulty: 2, RL: y
# Play multiple games
```

**What it tests:**
- RL agent initialization
- Rule adaptation
- Learning between games
- Model persistence

---

## 🔧 Advanced Testing Commands

### Test Specific Component: Maze Generation
```powershell
python -c "
from game import generate_maze
grid, start, exit = generate_maze(10, 'medium')
print(f'Maze generated: {len(grid)}x{len(grid[0])}')
print(f'Start: {start}, Exit: {exit}')
"
```

### Test Specific Component: Player System
```powershell
python -c "
from game.player import Player
from game.grid import Grid
p = Player(Grid(), (0, 0))
p.move('d', 1)
print(f'Player position: {p.position}')
print(f'Energy: {p.energy}')
"
```

### Test Specific Component: Pathfinding
```powershell
python -c "
from hints.hint_engine import bfs_pathfind
found, next_move, path, dist = bfs_pathfind((0, 0), (9, 9), 10)
print(f'Path found: {found}')
print(f'Distance: {dist}')
print(f'Next move: {next_move}')
"
```

### Test Specific Component: RL Agent
```powershell
python -c "
from rl.agent import DQNAgent
import numpy as np
agent = DQNAgent(state_dim=18, action_dim=10)
state = np.random.randn(18)
action = agent.get_action(state)
print(f'Selected action: {action}')
"
```

---

## 📊 Batch Testing Script

Save as `run_all_tests.py`:

```python
import subprocess
import sys

tests = [
    ("Unit Tests", "python test_game.py"),
    ("Demo", "python demo.py"),
    ("Main Entry", "python main.py"),
    ("Game Engine", "python game_engine.py"),
]

print("=" * 60)
print("EVORULES - BATCH TEST RUNNER")
print("=" * 60)

for name, cmd in tests:
    print(f"\n🧪 Running: {name}")
    print(f"   Command: {cmd}")
    print("-" * 60)
    result = subprocess.run(cmd, shell=True)
    if result.returncode == 0:
        print(f"✅ {name} PASSED")
    else:
        print(f"❌ {name} FAILED")
    print("-" * 60)

print("\n" + "=" * 60)
print("BATCH TEST COMPLETE")
print("=" * 60)
```

Run with:
```powershell
python run_all_tests.py
```

---

## 🎯 Quick Test Sequence (5 minutes)

If you have limited time, run this sequence:

```powershell
# Step 1: Unit tests (1 minute)
python test_game.py

# Step 2: See a demo (2 minutes)
python demo.py
# Select option 8 (Complete Game Session)

# Step 3: Play one game (2 minutes)
python game_engine.py
# Mode: 1, Difficulty: 2, RL: y, Size: 8
# Play a quick game
```

---

## 🧹 Cleanup (if needed)

```powershell
# Remove cache files
Remove-Item -Path __pycache__ -Recurse -Force
Remove-Item -Path game/__pycache__ -Recurse -Force
Remove-Item -Path hints/__pycache__ -Recurse -Force
Remove-Item -Path rl/__pycache__ -Recurse -Force

# Remove test cache
Remove-Item -Path .pytest_cache -Recurse -Force -ErrorAction SilentlyContinue
```

---

## 📋 Test Checklist

### Unit Testing
- [ ] Run `python test_game.py` → All 20 tests pass ✅

### Feature Testing
- [ ] Maze generation works
- [ ] Player tracking works
- [ ] Rules adapt correctly
- [ ] Hints are accurate
- [ ] RL agent functions
- [ ] Game loop
- [ ] Statistics tracking

### Mode Testing
- [ ] Classic mode playable
- [ ] AI vs Player mode works
- [ ] Chaos mode functional

### Difficulty Testing
- [ ] Easy difficulty playable
- [ ] Medium difficulty playable
- [ ] Hard difficulty playable

### Size Testing
- [ ] 5x5 maze works
- [ ] 10x10 maze works
- [ ] 15x15 maze works
- [ ] 20x20 maze works

### RL Testing
- [ ] RL enabled mode works
- [ ] RL disabled mode works
- [ ] Model persistence works

### Documentation
- [ ] EVORULES_GUIDE.md readable
- [ ] README_COMPLETE.md readable
- [ ] IMPLEMENTATION_SUMMARY.md readable
- [ ] QUICK_REFERENCE.md readable

---

## 🚨 Troubleshooting Commands

### Check Python Version
```powershell
python --version
# Should be 3.7 or higher
```

### Check NumPy Installation
```powershell
python -c "import numpy; print(numpy.__version__)"
```

### Check All Imports
```powershell
python -c "
from game import *
from game.grid import *
from game.player import *
from game.rules import *
from hints.hint_engine import *
from rl.agent import *
from rl.state import *
from rl.reward import *
print('✅ All imports successful!')
"
```

### Check File Structure
```powershell
Get-ChildItem -Path . -Recurse -Include "*.py" | Select-Object FullName
```

### Run with Verbose Output
```powershell
python -u game_engine.py
# -u = unbuffered output
```

### Test with Debug Logging
```powershell
python -c "
import logging
logging.basicConfig(level=logging.DEBUG)
from game_engine import GameEngine, GameMode
game = GameEngine(GameMode.CLASSIC, use_rl=True)
game.initialize_game()
"
```

---

## 📈 Performance Testing

### Measure Maze Generation Time
```powershell
python -c "
import time
from game import generate_maze

start = time.time()
for i in range(100):
    grid, _, _ = generate_maze(10, 'medium')
end = time.time()

print(f'Generated 100 mazes in {end-start:.3f}s')
print(f'Average time: {(end-start)/100*1000:.2f}ms')
"
```

### Measure Pathfinding Time
```powershell
python -c "
import time
from hints.hint_engine import bfs_pathfind

start = time.time()
for i in range(100):
    found, _, _, _ = bfs_pathfind((0,0), (9,9), 10)
end = time.time()

print(f'Pathfinding 100 times in {end-start:.3f}s')
print(f'Average time: {(end-start)/100*1000:.2f}ms')
"
```

### Measure Test Suite Time
```powershell
python -m pytest test_game.py -v --tb=short
```

---

## ✅ Expected Results Summary

| Test | Expected Result |
|------|-----------------|
| Unit tests | 20/20 passing ✅ |
| Demo menu | Shows 8 options |
| Classic mode | Playable, wins possible |
| AI vs Player | Both agents compete |
| Chaos mode | Rules change every 20 moves |
| Easy difficulty | Few walls, quick wins |
| Medium difficulty | Balanced challenge |
| Hard difficulty | Many walls, tough wins |
| Hint system | Accurate next move |
| RL enabled | Rules adapt between games |
| All imports | No errors |

---

## 🎯 Final Verification

Run this to verify everything works:

```powershell
Write-Host "🧪 EVORULES - FINAL VERIFICATION" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Green

# Test 1: Unit Tests
Write-Host "`n1️⃣ Running unit tests..." -ForegroundColor Cyan
python test_game.py 2>&1 | Select-String -Pattern "OK|FAILED"

# Test 2: Imports
Write-Host "`n2️⃣ Checking imports..." -ForegroundColor Cyan
python -c "from game import *; from hints import *; from rl import *; print('✅ All imports OK')"

# Test 3: Game startup
Write-Host "`n3️⃣ Checking game startup..." -ForegroundColor Cyan
python -c "from game_engine import GameEngine; print('✅ Game engine loads OK')"

Write-Host "`n✅ VERIFICATION COMPLETE" -ForegroundColor Green
```

---

**All commands ready to copy and paste!** 🚀

