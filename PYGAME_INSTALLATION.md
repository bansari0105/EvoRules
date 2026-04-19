# 🎮 EVORULES Pygame GUI - Complete Installation Guide

## ✅ System Requirements

- **Python**: 3.7 or higher
- **OS**: Windows, macOS, or Linux
- **RAM**: 512MB minimum
- **Storage**: 100MB free space
- **Display**: 1400x900 or higher resolution recommended

---

## 📦 Installation Steps

### Step 1: Install Pygame

#### Option A: From requirements.txt (Recommended)
```bash
cd E:\EvoRules
pip install -r requirements.txt
```

#### Option B: Install Pygame directly
```bash
pip install pygame>=2.1.0
```

#### Option C: Install with pip (Specific version)
```bash
pip install pygame==2.4.0
```

### Step 2: Verify Installation

Test that pygame works:
```bash
python -c "import pygame; print('✅ Pygame installed:', pygame.__version__)"
```

Expected output:
```
✅ Pygame installed: 2.4.0
```

### Step 3: Verify EVORULES Files

Check that all files are present:
```bash
cd E:\EvoRules
dir *.py | findstr pygame_
```

Should show:
```
pygame_ui.py
pygame_game.py
```

---

## 🚀 Launch the Game

### Start Pygame GUI Version
```bash
cd E:\EvoRules
python pygame_game.py
```

### Start Text Version (Original)
```bash
cd E:\EvoRules
python game_engine.py
```

---

## 🎮 First Game

1. **Launch**: `python pygame_game.py`
2. **Wait**: Game window opens (5-10 seconds)
3. **Select Mode**: Use W/S arrow keys
   - CLASSIC (recommended for first play)
   - AI vs PLAYER (compete with AI)
   - CHAOS (extreme difficulty!)
4. **Press ENTER**: Game starts
5. **Move**: Use WASD keys to navigate
6. **Goal**: Reach the cyan glowing square
7. **Exit**: Press Q to quit at any time

---

## ⚡ Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'pygame'"

**Solution 1**: Install pygame with pip
```bash
pip install pygame>=2.1.0
```

**Solution 2**: Install from requirements
```bash
pip install -r requirements.txt
```

**Solution 3**: Check Python version
```bash
python --version  # Should be 3.7+
```

---

### Issue: "No module named 'game_engine'"

**Solution**: Make sure you're in the correct directory
```bash
cd E:\EvoRules
python pygame_game.py
```

---

### Issue: Game window crashes or doesn't open

**Try**: Run with Python unbuffered mode
```bash
python -u pygame_game.py
```

Or check for graphics issues:
```bash
python -c "import pygame; pygame.init(); pygame.display.set_mode((800,600)); print('✅ Display works')"
```

---

### Issue: Game is slow or laggy

**Solutions**:
1. Close other applications
2. Check if other heavy programs running
3. Update graphics drivers
4. Try running with: `python pygame_game.py`

---

### Issue: Keyboard input not responding

**Solution**: Focus the game window by clicking on it
- The game requires focus to receive input
- Press Alt+Tab to switch to the game window

---

## 📊 Pygame Installation Guide by OS

### Windows 10/11

```bash
# Method 1: Using pip
pip install pygame>=2.1.0

# Method 2: Using requirements file
pip install -r requirements.txt

# Verify
python -c "import pygame; print(pygame.__version__)"
```

### macOS

```bash
# Using pip (Homebrew Python recommended)
pip install pygame>=2.1.0

# Or using Homebrew
brew install pygame

# Verify
python3 -c "import pygame; print(pygame.__version__)"
```

### Linux (Ubuntu/Debian)

```bash
# Install system dependencies first
sudo apt-get install python3-pygame

# Or use pip
pip install pygame>=2.1.0

# Verify
python3 -c "import pygame; print(pygame.__version__)"
```

---

## 🔧 Advanced Configuration

### Run in Full-Screen

Edit `pygame_game.py`, find:
```python
self.screen = pygame.display.set_mode((width, height))
```

Change to:
```python
self.screen = pygame.display.set_mode((width, height), pygame.FULLSCREEN)
```

### Change Resolution

Edit `pygame_game.py`, find:
```python
self.renderer = GameRenderer(width=1400, height=900)
```

Change dimensions:
```python
self.renderer = GameRenderer(width=1920, height=1080)  # 1080p
```

### Disable Particles (For Low Performance)

Edit `pygame_ui.py`, find:
```python
self.particle_system.draw(self.screen)
```

Comment out:
```python
# self.particle_system.draw(self.screen)
```

---

## 📋 Minimum vs Recommended Specs

### Minimum (Will run but slower)
- Python 3.7
- 512MB RAM
- 1024x768 resolution
- Integrated graphics

### Recommended (Smooth experience)
- Python 3.8+
- 2GB RAM
- 1400x900+ resolution
- Discrete GPU

### Optimal (Best experience)
- Python 3.10+
- 4GB+ RAM
- 1440p+ resolution
- Modern dedicated GPU

---

## 🚀 Quick Start Commands

### Copy-paste these commands:

```bash
# Navigate to project
cd E:\EvoRules

# Install dependencies (if needed)
pip install pygame>=2.1.0

# Verify installation
python -c "import pygame; print('✅ Ready to play!')"

# Launch the game
python pygame_game.py
```

---

## 📖 Documentation Files

After installation, read:

1. **PYGAME_QUICK_START.md** - Get playing in 3 minutes
2. **PYGAME_GUI_GUIDE.md** - Complete user guide
3. **PYGAME_IMPLEMENTATION_SUMMARY.md** - Technical details
4. **TESTING_COMMANDS.md** - How to test both versions

---

## ✨ Enjoy

You now have a **professional, modern game** with:

✅ Neon futuristic visuals
✅ Smooth 60 FPS animations
✅ Real-time AI comparison
✅ Multiple game modes
✅ Engaging visual feedback
✅ Responsive controls

### Play Now:
```bash
python pygame_game.py
```

---

## 💡 Next Steps

After installation:

1. **Play a few games** to learn the mechanics
2. **Try different modes** (Classic, AI vs Player, Chaos)
3. **Beat the AI** to prove your strategy
4. **Explore customization** (see PYGAME_GUI_GUIDE.md)
5. **Enjoy the visual experience!**

---

## 🆘 Need Help?

### Getting pygame to work

**Step-by-step verification:**

```bash
# 1. Check Python is installed
python --version

# 2. Check pip is available
pip --version

# 3. Install pygame
pip install pygame>=2.1.0

# 4. Verify pygame works
python -c "import pygame; print('✅ Success!')"

# 5. Run the game
python pygame_game.py
```

### Common error fixes

| Error | Fix |
|-------|-----|
| `ModuleNotFoundError: pygame` | `pip install pygame` |
| `No module named 'game'` | `cd E:\EvoRules` |
| `pygame.error` | Update graphics drivers |
| Import errors | `pip install -r requirements.txt` |

---

## 🎮 You're Ready!

Everything is configured. Time to play!

```
python pygame_game.py
```

Have fun with EVORULES! 🚀✨

