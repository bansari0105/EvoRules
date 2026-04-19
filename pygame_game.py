# -*- coding: utf-8 -*-
"""
EVORULES Pygame Integration - Simplified & Fixed
Connects pygame UI with the existing game engine
"""

import sys
import pygame
import time
from typing import Optional
from pygame_ui import GameRenderer, GameMode
from game_engine import GameEngine, GameMode as EngineGameMode


class PygameGameSession:
    """Manages a complete game session with pygame rendering"""
    
    def __init__(self):
        """Initialize pygame and renderer"""
        pygame.init()
        self.renderer = GameRenderer(width=1400, height=900)
        self.game_engine: Optional[GameEngine] = None
        self.is_running = True
    
    def select_game_mode(self) -> tuple:
        """Show mode selection screen and get user choice"""
        try:
            print("[MENU] Showing mode selection screen...")
            mode_name = self.renderer.draw_start_screen()
            print(f"[MENU] User selected: {mode_name}")
            
            # Map pygame UI mode to engine mode
            mode_map = {
                "CLASSIC": "CLASSIC",
                "AI vs PLAYER": "AI_VS_PLAYER",
                "CHAOS": "CHAOS"
            }
            
            engine_mode_name = mode_map.get(mode_name, "CLASSIC")
            engine_mode = EngineGameMode[engine_mode_name]
            
            print(f"[MENU] Mapped to engine mode: {engine_mode}")
            return engine_mode, mode_name
            
        except Exception as e:
            print(f"[ERROR] Mode selection failed: {e}")
            import traceback
            traceback.print_exc()
            raise
    
    def play_single_game(self):
        """Play one complete game"""
        try:
            print("\n[GAME] Starting new game...")
            
            # Select game mode
            engine_mode, mode_name = self.select_game_mode()
            
            # Game configuration
            difficulty = "medium"
            grid_size = 10
            use_rl = True
            
            # Create game engine
            print(f"[GAME] Creating GameEngine with mode={engine_mode}...")
            self.game_engine = GameEngine(
                mode=engine_mode,
                use_rl=use_rl,
                difficulty=difficulty,
                grid_size=grid_size
            )
            
            # Setup renderer grid
            print(f"[GAME] Setting up grid rendering ({grid_size}x{grid_size})...")
            self.renderer.setup_grid_rendering(grid_size, grid_size)
            
            # Initialize game
            print("[GAME] Initializing game engine...")
            self.game_engine.initialize_game()
            print("[GAME] ✓ Game initialized!")
            
            # Run the game loop
            print("[GAME] Starting game loop...")
            return self.run_game_loop(mode_name, difficulty)
            
        except Exception as e:
            print(f"[ERROR] Game initialization failed: {e}")
            import traceback
            traceback.print_exc()
            return "quit"
    
    def run_game_loop(self, mode_name: str, difficulty: str) -> str:
        """Main game loop with rendering"""
        try:
            print("[LOOP] Game loop started")
            
            clock = pygame.time.Clock()
            game_complete = False
            max_frames = 0
            move_counter = 0
            ai_move_counter = 0
            ai_pos = None
            
            # Check if this is AI vs Player mode
            is_ai_mode = self.game_engine.mode == EngineGameMode.AI_VS_PLAYER
            
            while self.is_running and not game_complete:
                dt = clock.tick(60) / 1000.0  # 60 FPS
                max_frames += 1
                
                # Handle events
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        print("[INPUT] Window closed")
                        return "quit"
                    
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                            print("[INPUT] Quit requested")
                            return "quit"
                        
                        elif event.key == pygame.K_h:
                            print("[INPUT] Hint requested")
                            self.renderer.add_message("Hint: Head towards the cyan goal!", 3.0, self.renderer.colors.HIGHLIGHT)
                        
                        # Movement keys
                        elif event.key in [pygame.K_w, pygame.K_UP]:
                            print("[INPUT] UP pressed")
                            self.execute_move('u')
                            move_counter += 1
                        
                        elif event.key in [pygame.K_s, pygame.K_DOWN]:
                            print("[INPUT] DOWN pressed")
                            self.execute_move('d')
                            move_counter += 1
                        
                        elif event.key in [pygame.K_a, pygame.K_LEFT]:
                            print("[INPUT] LEFT pressed")
                            self.execute_move('l')
                            move_counter += 1
                        
                        elif event.key in [pygame.K_d, pygame.K_RIGHT]:
                            print("[INPUT] RIGHT pressed")
                            self.execute_move('r')
                            move_counter += 1
                
                # Get game state
                player_pos = self.game_engine.player.position
                goal_pos = self.game_engine.exit_pos
                grid = self.game_engine.grid
                
                # AI moves (every 3 player moves)
                ai_pos = None
                if is_ai_mode and self.game_engine.ai_player:
                    ai_pos = self.game_engine.ai_player.position
                    # AI makes a move every N frames
                    if max_frames % 20 == 0:  # AI moves periodically
                        ai_action = self.game_engine.ai_get_action(self.game_engine.ai_player)
                        self.execute_ai_move(ai_action)
                        ai_move_counter += 1
                        print(f"[AI] Move #{ai_move_counter}: {ai_action}")
                    ai_pos = self.game_engine.ai_player.position
                
                # Prepare stats for rendering
                stats = {
                    'moves': move_counter,
                    'energy': self.game_engine.player.energy,
                    'rule': 'Standard'
                }
                
                # Update and render
                self.renderer.update(dt)
                self.renderer.draw_frame(
                    grid=grid,
                    player_pos=player_pos,
                    goal_pos=goal_pos,
                    stats=stats,
                    game_mode=GameMode.AI_VS_PLAYER if is_ai_mode else GameMode.CLASSIC,
                    difficulty=difficulty,
                    ai_pos=ai_pos
                )
                
                # Check if goal reached (player wins)
                if player_pos == goal_pos:
                    print(f"\n[GAME] ✓ PLAYER REACHED GOAL! Moves: {move_counter}")
                    self.renderer.trigger_goal_reached()
                    game_complete = True
                    time.sleep(2.0)
                    
                    # Show result screen
                    result_stats = {
                        'success': True,
                        'moves': move_counter,
                        'energy_used': 100 - self.game_engine.player.energy,
                        'efficiency': min(100, max(0, 100 - move_counter * 2))
                    }
                    
                    # Add AI stats if in AI mode
                    ai_stats = None
                    if is_ai_mode and self.game_engine.ai_player:
                        ai_stats = {
                            'moves': ai_move_counter,
                            'efficiency': min(100, max(0, 100 - ai_move_counter * 2))
                        }
                    
                    print("[GAME] Showing result screen...")
                    result = self.renderer.draw_result_screen(result_stats, ai_stats)
                    print(f"[GAME] Result screen returned: {result}")
                    return result
                
                # Check if AI reached goal first (AI wins)
                if is_ai_mode and ai_pos and ai_pos == goal_pos:
                    print(f"\n[GAME] ✗ AI REACHED GOAL FIRST! Moves: {ai_move_counter}")
                    game_complete = True
                    time.sleep(2.0)
                    
                    result_stats = {
                        'success': False,
                        'moves': move_counter,
                        'energy_used': 100 - self.game_engine.player.energy,
                        'efficiency': min(100, max(0, 100 - move_counter * 2))
                    }
                    
                    ai_stats = {
                        'moves': ai_move_counter,
                        'efficiency': min(100, max(0, 100 - ai_move_counter * 2))
                    }
                    
                    print("[GAME] Showing result screen...")
                    result = self.renderer.draw_result_screen(result_stats, ai_stats)
                    print(f"[GAME] Result screen returned: {result}")
                    return result
                
                # Prevent infinite loops
                if max_frames > 60 * 60 * 5:  # 5 minutes max
                    print("[GAME] ⏱ Game time limit reached")
                    return "quit"
            
            print("[LOOP] Game loop ended normally")
            return "quit"
            
        except Exception as e:
            print(f"[ERROR] Game loop failed: {e}")
            import traceback
            traceback.print_exc()
            return "quit"
    
    def execute_move(self, direction: str):
        """Execute a player move"""
        try:
            if not self.game_engine:
                return
            
            row, col = self.game_engine.player.position
            row, col = int(row), int(col)
            
            # Calculate new position
            direction_map = {
                'u': (-1, 0),
                'd': (1, 0),
                'l': (0, -1),
                'r': (0, 1)
            }
            
            dr, dc = direction_map.get(direction, (0, 0))
            new_row, new_col = row + dr, col + dc
            grid_size = len(self.game_engine.grid)
            
            # Check bounds
            if not (0 <= new_row < grid_size and 0 <= new_col < grid_size):
                self.renderer.add_message("Out of bounds!", 1.0, self.renderer.colors.WARNING)
                return
            
            # Check wall
            if self.game_engine.grid[new_row][new_col] == '#':
                self.renderer.add_message("Wall!", 1.0, self.renderer.colors.WARNING)
                return
            
            # Move is valid
            self.game_engine.player.position = (new_row, new_col)
            self.renderer.add_message(f"Moved", 0.3, self.renderer.colors.SUCCESS)
            
        except Exception as e:
            print(f"[ERROR] Move execution failed: {e}")
    
    def execute_ai_move(self, direction_tuple: tuple):
        """Execute an AI player move"""
        try:
            if not self.game_engine or not self.game_engine.ai_player:
                return
            
            row, col = self.game_engine.ai_player.position
            row, col = int(row), int(col)
            
            # direction_tuple is like (-1, 0), (1, 0), (0, -1), (0, 1)
            dr, dc = direction_tuple
            new_row, new_col = row + dr, col + dc
            grid_size = len(self.game_engine.grid)
            
            # Check bounds
            if not (0 <= new_row < grid_size and 0 <= new_col < grid_size):
                return
            
            # Check wall
            if self.game_engine.grid[new_row][new_col] == '#':
                return
            
            # Move is valid
            self.game_engine.ai_player.position = (new_row, new_col)
            
        except Exception as e:
            print(f"[ERROR] AI move execution failed: {e}")
    
    def play(self):
        """Main game session loop"""
        try:
            session_complete = False
            while self.is_running and not session_complete:
                result = self.play_single_game()

                print(f"\n[RESULT] Game returned: {result}")

                if result == "play_again":
                    print("[SESSION] ▶️  Playing again...")
                    time.sleep(0.5)  # Brief pause before next game
                    session_complete = False
                elif result == "home":
                    print("[SESSION] 🏠 Returning to home menu...")
                    time.sleep(0.5)  # Brief pause before next game
                    session_complete = False
                elif result == "quit":
                    print("[SESSION] ⏹️  User quit")
                    session_complete = True
                else:
                    print("[SESSION] 🛑 Game session ended")
                    session_complete = True

        except KeyboardInterrupt:
            print("\n[SESSION] Interrupted by user")
        except Exception as e:
            print(f"[SESSION ERROR] {e}")
            import traceback
            traceback.print_exc()
        finally:
            print("[CLEANUP] Shutting down...")
            self.renderer.quit()
            print("[CLEANUP] Done!")


def main():
    """Main entry point"""
    print("=" * 60)
    print("🎮 EVORULES - Pygame GUI Edition")
    print("=" * 60)
    print("Controls: WASD/Arrows = Move | H = Hint | Q/ESC = Quit")
    print("=" * 60 + "\n")
    
    session = PygameGameSession()
    session.play()


if __name__ == "__main__":
    main()
