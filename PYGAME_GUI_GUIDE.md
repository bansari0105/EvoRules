# 🎮 EVORULES Pygame GUI - Visual Experience Guide

## 🚀 Getting Started with Pygame GUI

### Installation

```bash
# Install pygame
pip install pygame>=2.1.0

# Or update requirements
pip install -r requirements.txt
```

### Launch the Pygame GUI

```bash
cd E:\EvoRules
python pygame_game.py
```

---

## 🎨 Visual Design Overview

### Color Scheme
The game uses a **futuristic neon theme** with dark backgrounds:

| Element | Color | Purpose |
|---------|-------|---------|
| **Player** | Neon Green | Your avatar, primary focus |
| **AI Entity** | Neon Pink/Red | Opponent entity (AI vs Player mode) |
| **Goal/Exit** | Cyan Glow | Target destination |
| **Walls** | Dark Blue-Gray | Maze structure |
| **Path** | Dark Blue | Traversable space |
| **Accents** | Gold/Neon Green | UI highlights |

### Layout Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    TOP PANEL                            │
│  EVORULES | MODE: CLASSIC | DIFFICULTY: MEDIUM | AI ✓  │
├─────────────────────────────────────────────────────────┤
│                                                         │
│                                                         │
│        ┌──────────────────────────────┐               │
│        │                              │               │
│        │      MAZE GRID AREA          │               │
│        │      (Centered)              │               │
│        │                              │               │
│        │  Player: 🟩                  │               │
│        │  Goal: 🟦 (glowing)          │               │
│        │  AI: 🟥 (AI vs Player mode)  │               │
│        │                              │               │
│        └──────────────────────────────┘               │
│                                                         │
├─────────────────────────────────────────────────────────┤
│ PLAYER    | MOVES: 23 | ENERGY: 72  |                │
│           | ACTIVE RULES: expensive_right |           │
│ AI STATUS | EFFICIENCY: 78%          |               │
│           | CONTROLS: WASD Move H Hint Q Quit       │
└─────────────────────────────────────────────────────────┘
```

---

## 🎮 Game Features & Visual Feedback

### 1. Smooth Movement
- **Transition**: Movement is animated, not instant
- **Visual Flow**: Entity glides to new cell
- **Particle Effects**: Small particles on movement for game feel

### 2. Rule Change Visualization

When rules change:
- **Alert**: Orange "⚠ RULE CHANGE" message appears
- **Effect**: Affected tiles pulse with glowing borders
- **Feedback**: Particles burst from the changed area
- **Example**: "⚠ RULE CHANGE: Walls are moving!"

### 3. AI Presence (AI vs Player Mode)

- **Real-time Display**: AI position shown on grid
- **Glow Effect**: Distinct red glow around AI entity
- **Label**: "AI" text overlay on AI entity
- **Comparison**: End screen shows:
  - Player moves vs AI moves
  - Efficiency comparison
  - Who solved it faster

### 4. Goal Reached Animation

When you reach the exit:
- **Glow Pulse**: Goal pulsates with expanding glow
- **Particles**: Burst of cyan particles
- **Message**: "✓ EXIT REACHED!" notification
- **Feedback**: Screen effects celebrate completion

### 5. Energy Status

- **Color Change**: Energy bar changes from green to red as it depletes
- **Warning**: If energy falls below 30%, text turns red
- **Feedback**: Visual urgency when running low

### 6. Dynamic Maze Updates

- **Wall Changes**: Visual pulse animation on changed walls
- **Smooth Transition**: Grid updates smoothly
- **Visual Feedback**: Particles indicate which cells changed
- **Environment Feel**: Maze feels "alive" and reactive

---

## 🎯 Controls

### Keyboard Controls

| Key | Action |
|-----|--------|
| **W** / **↑** | Move UP |
| **S** / **↓** | Move DOWN |
| **A** / **←** | Move LEFT |
| **D** / **→** | Move RIGHT |
| **H** | Get HINT (BFS pathfinding) |
| **Q** | QUIT game |

### Start Screen

| Key | Action |
|-----|--------|
| **W/S** | Select game mode |
| **ENTER** | Start selected mode |

### Result Screen

| Key | Action |
|-----|--------|
| **ENTER** | Play again |
| **Q** | Quit to main menu |

---

## 📊 Information Panels

### Top Panel

```
EVORULES | MODE: AI_VS_PLAYER | DIFFICULTY: HARD | AI SYSTEM: ACTIVE
```

Shows:
- **Game Title** in neon green
- **Current Game Mode** (affects rule behavior)
- **Difficulty Level** (affects wall density & penalties)
- **AI Status** (✓ when active)

### Bottom Panel - Left Side (Player Stats)

```
PLAYER
Moves: 25
Energy: 65
```

- **Moves Counter**: Total moves taken
- **Energy Display**: Current energy (0-100)
- **Color**: Green (healthy), Yellow (caution), Red (critical)

### Bottom Panel - Center (Active Rules)

```
ACTIVE RULES
expensive_right
```

Shows which rule configuration is currently active:
- Standard
- expensive_right
- anti_spam
- no_backtrack
- probabilistic
- path_memory
- balanced
- hard_mode
- free_left
- adaptive

### Bottom Panel - Right Side (Controls)

```
CONTROLS
WASD: Move | H: Hint | Q: Quit
```

Always-visible control reminder.

---

## 🎬 Screen Transitions

### 1. Start Screen
```
========================================
           EVORULES
    AI-Driven Evolving Maze
========================================

SELECT GAME MODE

  ► CLASSIC
    AI vs PLAYER
    CHAOS

Use W/S to select, Enter to start
```

### 2. Gameplay Screen
- Main interactive screen
- Real-time maze rendering
- Live statistics
- Floating messages for events

### 3. Result Screen
```
                ESCAPE SUCCESSFUL
              
              PLAYER PERFORMANCE        AI PERFORMANCE
              Steps Taken: 32            Steps Taken: 18
              Energy Used: 35            Efficiency: 95%
              Time: 2m 15s
              Efficiency: 82%

         You were 13% less efficient than AI
         
Press ENTER to play again, Q to quit
```

---

## ✨ Visual Effects

### Particle System
- **Emission**: Triggered by:
  - Rule changes (orange particles)
  - Goal reached (cyan particles)
  - Wall changes (blue particles)
- **Behavior**: Particles fall with gravity
- **Fade**: Smooth alpha fade-out

### Pulsing Effects
- **Goal Glow**: Expands and contracts
- **Player Glow**: Subtle pulsing halo
- **AI Glow**: Distinct red pulsing

### Color Transitions
- **Energy Bar**: Green → Yellow → Red
- **Text Alerts**: Each color represents emotion
  - Green: Success
  - Orange: Warning/Alert
  - Red: Danger/Failure
  - Cyan: Information/Hint

### Animations
- **Move Transitions**: Smooth 0.1s transitions
- **Rule Changes**: 0.5s pulse effect
- **Goal Reach**: 1.0s expanding glow
- **Wall Changes**: 0.4s highlight effect

---

## 🎯 Game Modes - Visual Differences

### Classic Mode
- **Layout**: Stable and consistent
- **Colors**: Standard neon palette
- **Changes**: Smooth, predictable
- **Feel**: Challenging but fair
- **Visuals**: Clear, focused gameplay

### AI vs Player Mode
- **Layout**: Two entities visible
- **Colors**: Green (you) vs Red (AI)
- **Challenge**: Head-to-head comparison
- **Feel**: Competitive spirit
- **Visuals**: Both paths animated side-by-side
- **Result**: Detailed comparison screen

### Chaos Mode
- **Layout**: Unstable, frequent changes
- **Colors**: More frequent color shifts
- **Changes**: Rapid wall modifications
- **Feel**: Extreme difficulty
- **Visuals**: More particle effects, faster animations
- **Warning**: Orange alerts more frequent

---

## 💡 User Experience Enhancements

### Feedback Loop
1. **Player Input** → Key press
2. **Visual Feedback** → Movement animation
3. **Rule Reaction** → Cost calculation, particle effects
4. **Environmental Response** → Maze updates, particles
5. **Status Update** → Stats refresh, messages appear

### Clarity
- **Grid**: Always centered and clearly visible
- **Entities**: Distinct colors and glows
- **Text**: High contrast on dark background
- **Spacing**: Comfortable readability
- **Size**: Scaled to screen for visibility

### Responsiveness
- **60 FPS** smooth rendering
- **Instant controls** – no input lag
- **Animations**: Never block gameplay
- **Messages**: Queue-based, non-blocking

---

## 🔧 Technical Features

### Modular Architecture
```
pygame_ui.py          ← Core rendering system
├── GameRenderer      ← Main display handler
├── Animation         ← Smooth transitions
├── ParticleSystem    ← Effect management
└── TextRenderer      ← Text handling

pygame_game.py        ← Integration layer
├── PygameGameSession ← Game flow manager
└── Integration       ← Connect to game_engine.py

game_engine.py        ← Existing game logic
```

### Performance Optimizations
- **Efficient Rendering**: Only redraw visible elements
- **Particle Limit**: Max 500 particles (prevents lag)
- **Font Caching**: Reuse rendered fonts
- **Delta Time**: Frame-rate independent logic

### Extensibility
- Easy to add:
  - New visual effects
  - Additional game modes
  - Custom UI elements
  - New animations
  - More particle types

---

## 🎓 Code Examples

### Creating a Custom Effect

```python
# Trigger custom effect
renderer.particle_system.emit(
    x=center_x,
    y=center_y,
    color=(255, 100, 0),  # Orange
    count=50,
    speed=150
)
```

### Adding a Message

```python
# Show temporary message
renderer.add_message(
    "⚠ RULE CHANGED!",
    lifetime=3.0,
    color=renderer.colors.WARNING
)
```

### Starting Animation

```python
# Trigger animation
renderer.trigger_rule_change("Expensive walls")
# Automatically:
# - Sends orange particles
# - Pulses for 0.5s
# - Displays message
# - Updates rule display
```

---

## 🎮 Example Gameplay Flow

1. **Launch**: `python pygame_game.py`
2. **Select Mode**: Choose Classic, AI vs Player, or Chaos
3. **Gameplay Starts**: Maze displays, player ready
4. **Move**: Press WASD to navigate
5. **Hint**: Press H to see optimal direction
6. **Challenge**: Rules adapt, energy depletes
7. **Victory**: Reach goal, particles burst
8. **Results**: See efficiency vs AI
9. **Replay**: Play again or quit

---

## 🚀 Performance Expectations

- **Resolution**: 1400x900 (adjustable)
- **FPS**: Consistent 60 FPS
- **Latency**: <16ms per frame
- **Memory**: ~150MB typical
- **CPU**: Minimal usage (efficient rendering)
- **GPU**: Uses GPU for acceleration

---

## 🎨 Customization

### Change Colors

Edit `ColorPalette` class:
```python
# In pygame_ui.py
PLAYER = (0, 255, 100)  # Neon green
AI = (255, 50, 100)      # Change to custom color
GOAL = (0, 200, 255)     # Cyan
```

### Adjust Animation Speed

```python
# In pygame_game.py
animation = Animation(duration=0.5)  # Change duration in seconds
```

### Modify Particle Amounts

```python
# In pygame_ui.py
self.particle_system.emit(..., count=50)  # Increase/decrease count
```

---

## 🐛 Troubleshooting

### Pygame Not Found
```bash
# Install pygame
pip install pygame>=2.1.0
```

### Low FPS / Lag
- Reduce max particles: `self.max_particles = 300` (was 500)
- Lower resolution: Create renderer with smaller width/height
- Disable particle system: Comment out `particle_system.draw()`

### Display Issues
- Windowed mode: Change `pygame.FULLSCREEN` to 0
- DPI Scaling: Update `width` and `height` parameters

---

## 📈 Future Enhancements

Potential additions:
- [ ] Sound effects and music
- [ ] Save/load game states
- [ ] Replay system
- [ ] Leaderboards
- [ ] Zoom controls
- [ ] Custom color themes
- [ ] Tutorial overlays
- [ ] Statistics tracking
- [ ] Difficulty progression
- [ ] Achievement system

---

## 🎉 Enjoy EVORULES!

The game is now a **visually engaging, modern experience** that feels like a real product.

**Launch it now**: `python pygame_game.py`

Experience the **AI-driven maze** with all its visual glory!

