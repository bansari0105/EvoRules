# -*- coding: utf-8 -*-
"""
EVORULES - Pygame Visual Interface
Modern futuristic UI with neon aesthetics, animations, and dynamic feedback
"""

import pygame
import sys
import math
import random
import time
from enum import Enum
from typing import Tuple, List, Dict, Optional
from dataclasses import dataclass
from datetime import datetime


# ============================================================================
# COLOR PALETTE - Neon Futuristic Theme
# ============================================================================

@dataclass
class ColorPalette:
    """Neon color scheme for EVORULES"""
    # Background
    BG_PRIMARY = (8, 12, 25)          # Deep dark blue
    BG_SECONDARY = (15, 20, 45)       # Slightly lighter
    
    # Main entities
    PLAYER = (0, 255, 100)            # Neon green
    AI = (255, 50, 100)               # Neon pink/red
    GOAL = (0, 200, 255)              # Cyan
    WALL = (40, 50, 80)               # Dark blue-gray
    PATH = (25, 35, 60)               # Dark path
    
    # UI Elements
    TEXT_PRIMARY = (220, 230, 255)    # Off-white
    TEXT_SECONDARY = (150, 160, 200)  # Muted blue
    TEXT_ACCENT = (0, 255, 100)       # Neon green
    
    # Effects
    HIGHLIGHT = (100, 200, 255)       # Light blue
    WARNING = (255, 150, 0)           # Orange warning
    SUCCESS = (0, 255, 100)           # Neon green success
    FAILURE = (255, 50, 50)           # Red failure
    
    # Grid
    GRID_PRIMARY = (50, 60, 100)      # Grid lines
    GRID_SECONDARY = (30, 40, 70)     # Subtle grid


class GameMode(Enum):
    """Visual game mode indicators"""
    CLASSIC = "CLASSIC"
    AI_VS_PLAYER = "AI_VS_PLAYER"
    CHAOS = "CHAOS"


# ============================================================================
# ANIMATION SYSTEM
# ============================================================================

class AnimationFrame:
    """Represents a frame in an animation"""
    def __init__(self, duration: float, value: float):
        self.duration = duration  # ms
        self.value = value        # 0.0-1.0 progress


class Animation:
    """Manages smooth animations"""
    def __init__(self, duration: float, easing='linear'):
        self.duration = duration
        self.elapsed = 0
        self.easing = easing
        self.is_active = True
    
    def update(self, dt: float) -> float:
        """Update animation, return progress 0.0-1.0"""
        if not self.is_active:
            return 1.0
        
        self.elapsed += dt
        progress = min(self.elapsed / self.duration, 1.0)
        
        if progress >= 1.0:
            self.is_active = False
            return 1.0
        
        # Apply easing
        if self.easing == 'ease_out':
            return 1.0 - (1.0 - progress) ** 2
        elif self.easing == 'ease_in':
            return progress ** 2
        
        return progress
    
    def is_complete(self) -> bool:
        """Check if animation finished"""
        return not self.is_active


# ============================================================================
# PARTICLE EFFECT SYSTEM
# ============================================================================

@dataclass
class Particle:
    """Individual particle for effects"""
    x: float
    y: float
    vx: float
    vy: float
    lifetime: float
    age: float = 0.0
    color: Tuple[int, int, int] = (100, 200, 255)
    size: float = 3.0


class ParticleSystem:
    """Manages particle effects"""
    def __init__(self):
        self.particles: List[Particle] = []
        self.max_particles = 500
    
    def emit(self, x: float, y: float, color: Tuple[int, int, int], 
             count: int = 20, speed: float = 100):
        """Create particles at position"""
        for _ in range(min(count, self.max_particles - len(self.particles))):
            angle = random.uniform(0, 2 * math.pi)
            v = speed * random.uniform(0.5, 1.5)
            particle = Particle(
                x=x, y=y,
                vx=v * math.cos(angle),
                vy=v * math.sin(angle),
                lifetime=random.uniform(0.3, 0.8),
                color=color,
                size=random.uniform(2, 5)
            )
            self.particles.append(particle)
    
    def update(self, dt: float):
        """Update all particles"""
        for particle in self.particles[:]:
            particle.age += dt
            if particle.age > particle.lifetime:
                self.particles.remove(particle)
            else:
                particle.x += particle.vx * dt
                particle.y += particle.vy * dt
                # Gravity effect
                particle.vy += 100 * dt
    
    def draw(self, surface: pygame.Surface):
        """Draw all particles"""
        for particle in self.particles:
            alpha = 1.0 - (particle.age / particle.lifetime)
            size = int(particle.size * alpha)
            if size > 0:
                pygame.draw.circle(
                    surface, particle.color,
                    (int(particle.x), int(particle.y)), size
                )


# ============================================================================
# TEXT RENDERING
# ============================================================================

class TextRenderer:
    """Handles text rendering with caching"""
    def __init__(self):
        self.fonts = {}
        self.font_cache = {}
    
    def get_font(self, size: int) -> pygame.font.Font:
        """Get or create font of specified size"""
        if size not in self.fonts:
            self.fonts[size] = pygame.font.Font(None, size)
        return self.fonts[size]
    
    def render(self, text: str, size: int, color: Tuple[int, int, int],
               bold: bool = False) -> pygame.Surface:
        """Render text to surface"""
        font = self.get_font(size)
        font.set_bold(bold)
        return font.render(text, True, color)
    
    def draw_text(self, surface: pygame.Surface, text: str, 
                  x: int, y: int, size: int = 24,
                  color: Tuple[int, int, int] = (220, 230, 255),
                  centered: bool = False, bold: bool = False):
        """Draw text on surface"""
        text_surf = self.render(text, size, color, bold=bold)
        if centered:
            x = x - text_surf.get_width() // 2
        surface.blit(text_surf, (x, y))
        return text_surf.get_rect(topleft=(x, y))


# ============================================================================
# GAME RENDERER
# ============================================================================

class GameRenderer:
    """Main rendering system for EVORULES"""
    
    def __init__(self, width: int = 1400, height: int = 900):
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("EVORULES - AI-Driven Evolving Maze")
        
        self.clock = pygame.time.Clock()
        self.fps = 60
        
        self.text_renderer = TextRenderer()
        self.particle_system = ParticleSystem()
        self.colors = ColorPalette()
        
        # Layout calculations
        self.margin = 20
        self.panel_height = 120
        self.top_panel_height = 80
        
        self.maze_area_x = self.margin
        self.maze_area_y = self.top_panel_height + self.margin
        self.maze_area_width = self.width - (2 * self.margin)
        self.maze_area_height = self.height - self.top_panel_height - self.panel_height - (3 * self.margin)
        
        # Animations
        self.rule_change_animation: Optional[Animation] = None
        self.goal_reached_animation: Optional[Animation] = None
        self.wall_change_animations: Dict[Tuple[int, int], Animation] = {}
        
        # Display state
        self.last_rule = ""
        self.last_mode = None
        self.messages: List[Tuple[str, float, Tuple[int, int, int]]] = []  # (text, lifetime, color)
    
    def setup_grid_rendering(self, grid_width: int, grid_height: int):
        """Calculate grid cell size based on maze dimensions"""
        self.grid_width = grid_width
        self.grid_height = grid_height
        
        # Calculate cell size
        max_cell_width = self.maze_area_width / grid_width
        max_cell_height = self.maze_area_height / grid_height
        self.cell_size = int(min(max_cell_width, max_cell_height))
        
        # Center the grid
        grid_pixel_width = self.cell_size * grid_width
        grid_pixel_height = self.cell_size * grid_height
        self.grid_x = self.maze_area_x + (self.maze_area_width - grid_pixel_width) // 2
        self.grid_y = self.maze_area_y + (self.maze_area_height - grid_pixel_height) // 2
    
    def add_message(self, text: str, lifetime: float = 2.0,
                    color: Tuple[int, int, int] = None):
        """Add a temporary message to the screen"""
        if color is None:
            color = self.colors.TEXT_ACCENT
        self.messages.append((text, lifetime, color))
    
    def update(self, dt: float):
        """Update animations and effects"""
        self.particle_system.update(dt)
        
        # Update animations
        if self.rule_change_animation and self.rule_change_animation.is_complete():
            self.rule_change_animation = None
        
        if self.goal_reached_animation and self.goal_reached_animation.is_complete():
            self.goal_reached_animation = None
        
        # Update wall animations
        completed = [k for k, v in self.wall_change_animations.items() if v.is_complete()]
        for key in completed:
            del self.wall_change_animations[key]
        
        # Update messages
        self.messages = [(text, lifetime - dt, color) 
                         for text, lifetime, color in self.messages 
                         if lifetime - dt > 0]
    
    def trigger_rule_change(self, rule_text: str):
        """Trigger rule change animation"""
        self.rule_change_animation = Animation(0.5)
        self.last_rule = rule_text
        self.add_message(f"⚠ RULE CHANGE: {rule_text}", 3.0, self.colors.WARNING)
        self.particle_system.emit(self.width // 2, 50, self.colors.WARNING, count=30)
    
    def trigger_goal_reached(self):
        """Trigger goal reached animation"""
        self.goal_reached_animation = Animation(1.0, easing='ease_out')
        self.add_message("✓ EXIT REACHED!", 2.0, self.colors.SUCCESS)
        center_x = self.grid_x + (self.grid_width * self.cell_size) // 2
        center_y = self.grid_y + (self.grid_height * self.cell_size) // 2
        self.particle_system.emit(center_x, center_y, self.colors.SUCCESS, count=50, speed=200)
    
    def trigger_wall_change(self, row: int, col: int):
        """Trigger animation for a wall change"""
        self.wall_change_animations[(row, col)] = Animation(0.4)
        x = self.grid_x + col * self.cell_size + self.cell_size // 2
        y = self.grid_y + row * self.cell_size + self.cell_size // 2
        self.particle_system.emit(x, y, self.colors.HIGHLIGHT, count=10)
    
    # ========================================================================
    # DRAWING METHODS
    # ========================================================================
    
    def draw_top_panel(self, game_mode: GameMode, difficulty: str):
        """Draw top info panel"""
        rect = pygame.Rect(0, 0, self.width, self.top_panel_height)
        pygame.draw.rect(self.screen, self.colors.BG_SECONDARY, rect)
        pygame.draw.line(self.screen, self.colors.GRID_PRIMARY, 
                        (0, self.top_panel_height), 
                        (self.width, self.top_panel_height), 2)
        
        # Title
        title_text = "EVORULES"
        self.text_renderer.draw_text(self.screen, title_text, 30, 15, 
                                      size=36, color=self.colors.TEXT_ACCENT, bold=True)
        
        # Status
        mode_text = f"MODE: {game_mode.value}"
        self.text_renderer.draw_text(self.screen, mode_text, 400, 15,
                                      size=18, color=self.colors.TEXT_PRIMARY)
        
        difficulty_text = f"DIFFICULTY: {difficulty.upper()}"
        self.text_renderer.draw_text(self.screen, difficulty_text, 400, 40,
                                      size=18, color=self.colors.TEXT_PRIMARY)
        
        # AI Status
        status_text = "AI SYSTEM: ACTIVE"
        self.text_renderer.draw_text(self.screen, status_text, self.width - 300, 25,
                                      size=16, color=self.colors.SUCCESS)
    
    def draw_bottom_panel(self, stats: Dict):
        """Draw bottom info panel"""
        panel_y = self.height - self.panel_height
        rect = pygame.Rect(0, panel_y, self.width, self.panel_height)
        pygame.draw.rect(self.screen, self.colors.BG_SECONDARY, rect)
        pygame.draw.line(self.screen, self.colors.GRID_PRIMARY,
                        (0, panel_y), (self.width, panel_y), 2)
        
        # Parse stats
        moves = stats.get('moves', 0)
        energy = stats.get('energy', 100)
        rule_name = stats.get('rule', 'Standard')
        
        # Left side - Player stats
        self.text_renderer.draw_text(self.screen, "PLAYER", 30, panel_y + 10,
                                      size=14, color=self.colors.TEXT_SECONDARY)
        self.text_renderer.draw_text(self.screen, f"Moves: {moves}", 30, panel_y + 30,
                                      size=16, color=self.colors.TEXT_PRIMARY)
        self.text_renderer.draw_text(self.screen, f"Energy: {energy}", 30, panel_y + 55,
                                      size=16, color=self.colors.TEXT_PRIMARY if energy > 30 else self.colors.FAILURE)
        
        # Center - Rules
        self.text_renderer.draw_text(self.screen, "ACTIVE RULES", self.width // 2, panel_y + 10,
                                      size=14, color=self.colors.TEXT_SECONDARY, centered=True)
        self.text_renderer.draw_text(self.screen, rule_name, self.width // 2, panel_y + 35,
                                      size=16, color=self.colors.TEXT_ACCENT, centered=True)
        
        # Right side - Instructions
        self.text_renderer.draw_text(self.screen, "CONTROLS", self.width - 200, panel_y + 10,
                                      size=14, color=self.colors.TEXT_SECONDARY)
        self.text_renderer.draw_text(self.screen, "WASD: Move | H: Hint | Q: Quit", self.width - 200, panel_y + 35,
                                      size=12, color=self.colors.TEXT_PRIMARY)
    
    def draw_grid(self, grid: List[List[str]], player_pos: Tuple[int, int],
                  goal_pos: Tuple[int, int], ai_pos: Optional[Tuple[int, int]] = None):
        """Draw the maze grid with all entities"""
        
        # Draw background
        grid_rect = pygame.Rect(self.grid_x - 5, self.grid_y - 5,
                               self.grid_width * self.cell_size + 10,
                               self.grid_height * self.cell_size + 10)
        pygame.draw.rect(self.screen, self.colors.BG_PRIMARY, grid_rect)
        pygame.draw.rect(self.screen, self.colors.GRID_PRIMARY, grid_rect, 2)
        
        # Draw cells
        for row in range(self.grid_height):
            for col in range(self.grid_width):
                x = self.grid_x + col * self.cell_size
                y = self.grid_y + row * self.cell_size
                cell_rect = pygame.Rect(x, y, self.cell_size, self.cell_size)
                
                cell_type = grid[row][col] if row < len(grid) and col < len(grid[row]) else '.'
                
                # Draw cell background
                if cell_type == '#':
                    # Wall
                    color = self.colors.WALL
                    
                    # Check for wall change animation
                    if (row, col) in self.wall_change_animations:
                        anim = self.wall_change_animations[(row, col)]
                        progress = anim.update(0.016)  # Rough dt
                        # Pulsing effect
                        intensity = int(100 * (1.0 + 0.5 * math.sin(progress * math.pi * 2)))
                        color = tuple(min(c + intensity, 255) for c in color)
                    
                    pygame.draw.rect(self.screen, color, cell_rect)
                else:
                    # Path
                    pygame.draw.rect(self.screen, self.colors.PATH, cell_rect)
                
                # Draw grid lines
                pygame.draw.rect(self.screen, self.colors.GRID_PRIMARY, cell_rect, 1)
        
        # Draw goal with glow
        goal_x = self.grid_x + goal_pos[1] * self.cell_size
        goal_y = self.grid_y + goal_pos[0] * self.cell_size
        goal_center = (goal_x + self.cell_size // 2, goal_y + self.cell_size // 2)
        
        # Pulsing goal glow
        if self.goal_reached_animation:
            progress = self.goal_reached_animation.update(0.016)
            glow_size = int(self.cell_size * 0.4 * (1.0 + 0.5 * math.sin(progress * math.pi)))
            pygame.draw.circle(self.screen, self.colors.GOAL, goal_center, glow_size, 3)
        else:
            glow_size = int(self.cell_size * 0.3)
            pygame.draw.circle(self.screen, self.colors.GOAL, goal_center, glow_size, 2)
        
        # Draw goal center
        pygame.draw.circle(self.screen, self.colors.GOAL, goal_center, self.cell_size // 4)
        
        # Draw AI if present
        if ai_pos:
            ai_x = self.grid_x + ai_pos[1] * self.cell_size
            ai_y = self.grid_y + ai_pos[0] * self.cell_size
            ai_center = (ai_x + self.cell_size // 2, ai_y + self.cell_size // 2)
            
            # AI glow
            pygame.draw.circle(self.screen, self.colors.AI, ai_center, self.cell_size // 3, 2)
            pygame.draw.circle(self.screen, self.colors.AI, ai_center, self.cell_size // 5)
            
            # AI label
            self.text_renderer.draw_text(self.screen, "AI", ai_x + 2, ai_y + 2,
                                          size=10, color=self.colors.AI)
        
        # Draw player
        player_x = self.grid_x + player_pos[1] * self.cell_size
        player_y = self.grid_y + player_pos[0] * self.cell_size
        player_center = (player_x + self.cell_size // 2, player_y + self.cell_size // 2)
        
        # Player glow
        pygame.draw.circle(self.screen, self.colors.PLAYER, player_center, self.cell_size // 3, 2)
        pygame.draw.circle(self.screen, self.colors.PLAYER, player_center, self.cell_size // 5)
    
    def draw_messages(self):
        """Draw floating messages"""
        y_offset = self.grid_y + 30
        for text, lifetime, color in self.messages:
            alpha = min(lifetime, 1.0)  # Fade in/out
            self.text_renderer.draw_text(self.screen, text, self.width // 2, y_offset,
                                          size=20, color=color, centered=True)
            y_offset += 40
    
    def draw_frame(self, grid: List[List[str]], player_pos: Tuple[int, int],
                   goal_pos: Tuple[int, int], stats: Dict, 
                   game_mode: GameMode, difficulty: str,
                   ai_pos: Optional[Tuple[int, int]] = None):
        """Draw complete frame"""
        # Fill background
        self.screen.fill(self.colors.BG_PRIMARY)
        
        # Draw panels
        self.draw_top_panel(game_mode, difficulty)
        self.draw_bottom_panel(stats)
        
        # Draw grid and entities
        self.draw_grid(grid, player_pos, goal_pos, ai_pos)
        
        # Draw particles
        self.particle_system.draw(self.screen)
        
        # Draw messages
        self.draw_messages()
        
        # Update display
        pygame.display.flip()
        self.clock.tick(self.fps)
    
    def draw_start_screen(self) -> str:
        """Draw start/menu screen - fully interactive"""
        selected = 0
        modes = ["CLASSIC", "AI vs PLAYER", "CHAOS"]
        
        print("\n" + "="*60)
        print("🎮 MENU SYSTEM ACTIVATED")
        print("="*60)
        print("✓ Window is ready for input")
        print(f"✓ Current selection: {modes[selected]}")
        print("✓ Press W/S or UP/DOWN to navigate")
        print("✓ Press ENTER to select, Q to quit")
        print("="*60 + "\n")
        
        selecting = True
        while selecting:
            try:
                # Fill screen
                self.screen.fill(self.colors.BG_PRIMARY)
                
                # Title
                self.text_renderer.draw_text(self.screen, "EVORULES", self.width // 2, 80,
                                              size=48, color=self.colors.TEXT_ACCENT, 
                                              bold=True, centered=True)
                
                self.text_renderer.draw_text(self.screen, "AI-Driven Evolving Maze", 
                                              self.width // 2, 140,
                                              size=24, color=self.colors.TEXT_SECONDARY, centered=True)
                
                # Mode selection header
                self.text_renderer.draw_text(self.screen, "SELECT GAME MODE", self.width // 2, 220,
                                              size=20, color=self.colors.TEXT_PRIMARY, centered=True)
                
                # Render all mode options with visual feedback
                for i, mode in enumerate(modes):
                    y = 300 + i * 80
                    # Highlight selected option
                    is_selected = (i == selected)
                    color = self.colors.SUCCESS if is_selected else self.colors.TEXT_SECONDARY
                    prefix = "▶ " if is_selected else "  "
                    weight = True if is_selected else False
                    
                    # Draw the mode option
                    self.text_renderer.draw_text(
                        self.screen, prefix + mode, 
                        self.width // 2, y,
                        size=24, color=color, centered=True, bold=weight
                    )
                
                # Instructions - clearer
                self.text_renderer.draw_text(
                    self.screen, "USE KEYBOARD ARROWS (↑↓) or W/S TO SELECT", 
                    self.width // 2, self.height - 140,
                    size=16, color=self.colors.HIGHLIGHT, centered=True
                )
                self.text_renderer.draw_text(
                    self.screen, "PRESS ENTER TO PLAY | Q TO QUIT", 
                    self.width // 2, self.height - 100,
                    size=16, color=self.colors.TEXT_SECONDARY, centered=True
                )
                
                # Show current selection
                self.text_renderer.draw_text(
                    self.screen, f"Selected: {modes[selected]}", 
                    self.width // 2, self.height - 50,
                    size=14, color=self.colors.TEXT_ACCENT, centered=True
                )
                
                # Update display FIRST
                pygame.display.flip()
                
                # Control frame rate (60 FPS)
                self.clock.tick(60)
                
                # PROCESS EVENTS
                events = pygame.event.get()
                
                if len(events) == 0:
                    # Optional: Uncomment if you want to see when no events occur
                    # print(".", end="", flush=True)
                    pass
                
                for event in events:
                    
                    # Handle window close
                    if event.type == pygame.QUIT:
                        print("\n[EVENT] Window close requested")
                        pygame.quit()
                        sys.exit()
                    
                    # Handle keyboard input
                    elif event.type == pygame.KEYDOWN:
                        key_name = pygame.key.name(event.key)
                        print(f"[INPUT] Key pressed: {key_name}")
                        
                        # Move UP
                        if event.key in [pygame.K_w, pygame.K_UP]:
                            selected = (selected - 1) % len(modes)
                            print(f"  → Moving UP. Now selected: {modes[selected]}")
                        
                        # Move DOWN
                        elif event.key in [pygame.K_s, pygame.K_DOWN]:
                            selected = (selected + 1) % len(modes)
                            print(f"  → Moving DOWN. Now selected: {modes[selected]}")
                        
                        # CONFIRM selection
                        elif event.key == pygame.K_RETURN:
                            print(f"[ACTION] Starting game: {modes[selected]}")
                            selecting = False
                        
                        # QUIT menu
                        elif event.key == pygame.K_q:
                            print("[ACTION] Quit requested by user")
                            pygame.quit()
                            sys.exit()
            
            except Exception as e:
                print(f"\n[ERROR] Exception in menu loop: {e}")
                import traceback
                traceback.print_exc()
                raise
        
        # Return selected mode
        print(f"\n[MENU] Selected mode: {modes[selected]}\n")
        return modes[selected]
    
    def draw_result_screen(self, stats: Dict, ai_stats: Dict = None):
        """Draw end game result screen with interactive menu"""
        # Menu options
        options = ["PLAY AGAIN", "HOME MENU", "QUIT"]
        selected = 0
        selecting = True

        # Wait for 1 second before accepting input (let animations finish)
        time.sleep(1.0)

        # Selection loop
        while selecting:
            self.clock.tick(self.fps)
            self.screen.fill(self.colors.BG_PRIMARY)

            # Result title
            if stats.get('success', False):
                title = "ESCAPE SUCCESSFUL"
                title_color = self.colors.SUCCESS
            else:
                title = "MISSION FAILED"
                title_color = self.colors.FAILURE

            self.text_renderer.draw_text(self.screen, title, self.width // 2, 40,
                                          size=48, color=title_color, centered=True, bold=True)

            # Player stats
            y = 120
            self.text_renderer.draw_text(self.screen, "PLAYER PERFORMANCE", 50, y,
                                          size=18, color=self.colors.TEXT_ACCENT)

            y += 40
            self.text_renderer.draw_text(self.screen, f"Steps: {stats.get('moves', 0)}",
                                          70, y, size=14, color=self.colors.TEXT_PRIMARY)
            y += 30
            self.text_renderer.draw_text(self.screen, f"Energy: {stats.get('energy_used', 0)}/100",
                                          70, y, size=14, color=self.colors.TEXT_PRIMARY)
            y += 30
            efficiency = stats.get('efficiency', 0)
            self.text_renderer.draw_text(self.screen, f"Efficiency: {efficiency:.1f}%",
                                          70, y, size=14, color=self.colors.TEXT_ACCENT, bold=True)

            # AI comparison if available
            if ai_stats:
                y = 120
                self.text_renderer.draw_text(self.screen, "AI PERFORMANCE", self.width - 380, y,
                                              size=18, color=self.colors.TEXT_ACCENT)

                y += 40
                self.text_renderer.draw_text(self.screen, f"Steps: {ai_stats.get('moves', 0)}",
                                              self.width - 360, y, size=14, color=self.colors.TEXT_PRIMARY)
                y += 30
                self.text_renderer.draw_text(self.screen, f"Efficiency: {ai_stats.get('efficiency', 0):.1f}%",
                                              self.width - 360, y, size=14, color=self.colors.TEXT_ACCENT, bold=True)

            # Menu options
            y = 350
            self.text_renderer.draw_text(self.screen, "WHAT'S NEXT?", self.width // 2, y,
                                          size=24, color=self.colors.TEXT_PRIMARY, centered=True, bold=True)

            y += 80
            for i, option in enumerate(options):
                is_selected = (i == selected)
                color = self.colors.SUCCESS if is_selected else self.colors.TEXT_SECONDARY
                prefix = "▶ " if is_selected else "  "
                weight = True if is_selected else False

                self.text_renderer.draw_text(
                    self.screen, prefix + option,
                    self.width // 2, y,
                    size=22, color=color, centered=True, bold=weight
                )
                y += 60

            # Instructions
            y = self.height - 80
            self.text_renderer.draw_text(
                self.screen, "USE ARROW KEYS (↑↓) or W/S TO SELECT",
                self.width // 2, y,
                size=14, color=self.colors.HIGHLIGHT, centered=True
            )
            self.text_renderer.draw_text(
                self.screen, "PRESS ENTER TO CONFIRM",
                self.width // 2, y + 35,
                size=14, color=self.colors.TEXT_SECONDARY, centered=True
            )

            pygame.display.flip()

            # Handle input
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "quit"
                elif event.type == pygame.KEYDOWN:
                    # Move UP
                    if event.key in [pygame.K_w, pygame.K_UP]:
                        selected = (selected - 1) % len(options)

                    # Move DOWN
                    elif event.key in [pygame.K_s, pygame.K_DOWN]:
                        selected = (selected + 1) % len(options)

                    # CONFIRM selection
                    elif event.key == pygame.K_RETURN:
                        selecting = False

                    # QUIT
                    elif event.key == pygame.K_q:
                        return "quit"

        # Return based on selection
        if selected == 0:
            return "play_again"
        elif selected == 1:
            return "home"
        else:
            return "quit"
    
    def quit(self):
        """Cleanup"""
        pygame.quit()


# ============================================================================
# PYGAME GAME WRAPPER
# ============================================================================

class PygameGameRunner:
    """Wrapper to run the game with pygame UI"""
    
    def __init__(self, renderer: GameRenderer):
        self.renderer = renderer
        self.running = True
    
    def run_game(self, game_engine, mode_str: str):
        """Run a complete game session with visual rendering"""
        # Setup renderer for grid size
        self.renderer.setup_grid_rendering(game_engine.grid_size, game_engine.grid_size)
        
        # Convert mode string to enum
        mode_map = {
            "CLASSIC": GameMode.CLASSIC,
            "AI vs PLAYER": GameMode.AI_VS_PLAYER,
            "CHAOS": GameMode.CHAOS
        }
        game_mode = mode_map.get(mode_str, GameMode.CLASSIC)
        
        # Initialize game
        game_engine.initialize_game()
        
        clock = pygame.time.Clock()
        game_running = True
        game_complete = False
        
        while game_running and self.running:
            dt = clock.tick(60) / 1000.0  # Delta time in seconds
            self.renderer.update(dt)
            
            # Handle input
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    game_running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_running = False
                    elif event.key == pygame.K_h:
                        # Hint system
                        self.renderer.add_message("💡 Get hint from game engine", 1.0)
            
            if not game_complete:
                # Get current game state
                grid = game_engine.grid
                player_pos = game_engine.player.position
                goal_pos = game_engine.goal_pos
                
                # Prepare stats
                stats = {
                    'moves': game_engine.player.move_counter,
                    'energy': game_engine.player.energy,
                    'rule': game_engine.rules.rule_set_name if hasattr(game_engine.rules, 'rule_set_name') else 'Standard'
                }
                
                # Draw frame
                self.renderer.draw_frame(
                    grid=grid,
                    player_pos=player_pos,
                    goal_pos=goal_pos,
                    stats=stats,
                    game_mode=game_mode,
                    difficulty=game_engine.difficulty
                )
                
                # Check if goal reached
                if player_pos == goal_pos:
                    self.renderer.trigger_goal_reached()
                    game_complete = True
                    # Show result screen
                    result_stats = {
                        'success': True,
                        'moves': game_engine.player.move_counter,
                        'energy_used': 100 - game_engine.player.energy,
                        'time': 0.0,  # Would need time tracking
                        'efficiency': 85.0  # Would calculate actual efficiency
                    }
                    self.renderer.draw_result_screen(result_stats)
                    game_running = False


if __name__ == "__main__":
    # Test the renderer
    renderer = GameRenderer()
    renderer.setup_grid_rendering(10, 10)
    
    # Show start screen
    mode = renderer.draw_start_screen()
    print(f"Selected mode: {mode}")
    
    renderer.quit()
