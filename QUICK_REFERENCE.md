# 🚀 EVORULES - Quick Reference Guide

## ⚡ Start Playing in 10 Seconds

```bash
cd E:\EvoRules
python game_engine.py
```

---

## 📋 Command Reference

### Run Commands
```bash
python game_engine.py    # Play the game (main entry)
python main.py          # Alternative entry point
python test_game.py     # Run 20 tests
python demo.py          # See 8 interactive demos
```

### In-Game Controls
```
W       Move UP
A       Move LEFT
S       Move DOWN
D       Move RIGHT
H       Get HINT
Q       QUIT game
```

---

## 🎮 Quick Feature List

### Game Modes
- **Classic**: Procedural maze + adaptive rules
- **AI vs Player**: Race the AI agent
- **Chaos**: Extreme difficulty, rules change frequently

### Difficulty Levels
- **Easy**: Fewer walls (15%), no penalties
- **Medium**: Standard walls (25%), moderate penalties
- **Hard**: Many walls (40%), high penalties, move failures (15%)

### Grid Sizes
- **Configurable**: 5x5 to 20x20
- **Default**: 10x10
- **Always Solvable**: 100% guaranteed path

---

## 📊 What Gets Tracked

After each game:
```
✓ Moves taken
✓ Energy used
✓ Time elapsed
✓ Backtracks
✓ Win/Loss status
✓ Performance metrics
```

---

## 🤖 How AI Learns

```
1. You play a game
   ↓
2. AI observes your behavior
   ↓
3. AI calculates reward
   ↓
4. AI updates its knowledge
   ↓
5. NEXT game: Rules adapt to YOU
```

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| `game_engine.py` | ⭐ Main game (run this) |
| `game/` | Game mechanics (don't edit unless extending) |
| `rl/` | AI learning system |
| `hints/` | Pathfinding algorithms |
| `test_game.py` | Tests (20 passing) |
| `demo.py` | Interactive demonstrations |

---

## 🧪 Testing

```bash
# Run all tests
python test_game.py

# Expected output:
# Ran 20 tests in 0.007s
# OK ✅
```

---

## 🎲 Documentation

```
Choose from:
├── EVORULES_GUIDE.md         (Complete reference)
├── README_COMPLETE.md        (User guide)
├── IMPLEMENTATION_SUMMARY.md (Technical details)
├── DELIVERY_SUMMARY.md       (Project summary)
└── This file                 (Quick reference)
```

---

## 🎯 Example Game Session

```
1. Run: python game_engine.py
2. Select Mode: 1 (Classic)
3. Select Difficulty: 2 (Medium)
4. Enable RL: y
5. Grid Size: 10
6. Watch maze generate
7. Play: w, d, s, a (to move)
8. Press h for hints
9. Reach E to win!
10. Game learns from your play
11. Next game rules adapt to you
```

---

## 💡 Pro Tips

### For Beginners
- Start with **Easy** difficulty
- Use **h** key frequently for hints
- Focus on reaching exit first

### For Advanced Players
- Try **Chaos Mode** for extreme challenge
- Play **AI vs Player** to see optimal strategy
- Watch statistics to improve performance

### For Learning
- Run `python demo.py` to see all features
- Check test file for code examples
- Read EVORULES_GUIDE.md for details

---

## 🔧 Customization

### Change Game Parameters
Edit `game_engine.py`:
```python
initial_energy = 100        # Starting energy
grid_size = 10              # Default size
rule_change_interval = 20   # Chaos mode interval
```

### Change RL Parameters
Edit `rl/agent.py`:
```python
learning_rate = 0.001       # How fast AI learns
gamma = 0.95               # Future reward importance
```

---

## ⚙️ Difficulty Comparison

| Aspect | Easy | Medium | Hard |
|--------|------|--------|------|
| Walls | 15% | 25% | 40% |
| Move Costs | 1x | 1-2x | 2-3x |
| Penalties | None | Moderate | High |
| Failures | 0% | 5% | 15% |
| Time Limit | None | None | None |
| Recommended | New | Regular | Expert |

---

## 🎮 Game Statistics Display

After each game:
```
📊 GAME STATISTICS
==================================
Result: 🎉 VICTORY / 💀 DEFEAT
Moves: XX
Energy Used: XX/100
Time: XX.Xs
Backtracks: X
```

---

## 🤖 RL Agent Learning

The agent learns which rules work best:

```
Action 0: Standard rules
Action 1: Expensive right moves
Action 2: Anti-spam penalties
Action 3: No-backtrack mode
Action 4: Probabilistic failures
Action 5: Path memory
Action 6: Balanced difficulty
Action 7: Hard mode
Action 8: Free left moves
Action 9: Adaptive difficulty
```

Each game: Agent picks best action → Rules change → Game difficulty adapts

---

## 🆘 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| "No module named 'game'" | Run from project root |
| Import error | `pip install numpy` |
| RL model not found | Normal - created on first run |
| Game freezes | Close and restart |
| Maze not solvable | Restart - all mazes are guaranteed solvable |

---

## 📈 Performance Metrics

```
Test Execution: ~7ms
Maze Generation: <100ms
Pathfinding (BFS): <50ms
Game Loop: Real-time
```

---

## 🎓 Learning Path

1. **Start**: `python game_engine.py` - Just play
2. **Understand**: `python demo.py` - See features
3. **Test**: `python test_game.py` - Verify system
4. **Learn**: Read EVORULES_GUIDE.md - Deep dive
5. **Extend**: Modify code - Add features

---

## 🏆 Achievement Markers

As you play, watch for:
- ✅ First victory
- ✅ Energy efficiency (use <50 energy)
- ✅ Fast completion (<50 moves)
- ✅ No backtracks (clean path)
- ✅ Beat the AI in AI vs Player mode

---

## 📞 Quick Support

### File Locations
```
Main game: e:\EvoRules\game_engine.py
Tests: e:\EvoRules\test_game.py
Demos: e:\EvoRules\demo.py
Docs: e:\EvoRules\*.md
```

### Getting Help
1. Read the inline docstrings
2. Check EVORULES_GUIDE.md
3. Run demo.py to see examples
4. Review test_game.py for code patterns

---

## 🎉 Quick Start Checklist

- [ ] `pip install numpy`
- [ ] `cd E:\EvoRules`
- [ ] `python game_engine.py`
- [ ] Select game mode
- [ ] Select difficulty
- [ ] Enable/disable RL
- [ ] Play and enjoy!

---

## 📊 File Quick Reference

```
PLAYING:
├── python game_engine.py    ← Main game
└── python main.py           ← Alternative

LEARNING:
├── python demo.py           ← See features
└── python test_game.py      ← Verify system

READING:
├── EVORULES_GUIDE.md        ← Complete guide
├── README_COMPLETE.md       ← User guide
└── IMPLEMENTATION_SUMMARY.md ← Technical

THIS FILE:
└── QUICK_REFERENCE.md       ← You are here
```

---

## ⚡ One-Liner Summary

**EVORULES**: AI learns from playing you. Maze changes. Rules adapt. Difficulty balances. Fun emerges.

**Play**: `python game_engine.py`

---

**Version**: 1.0
**Status**: ✅ Ready to play
**Updated**: April 2026

## 🎮 Have Fun! 🎮

