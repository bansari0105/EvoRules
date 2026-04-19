#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Debug version of pygame_game.py
"""

import sys
import pygame
import time
from typing import Optional, Dict

print("[DEBUG] Starting imports...")

try:
    from pygame_ui import GameRenderer, GameMode
    print("[DEBUG] ✓ Imported from pygame_ui")
except Exception as e:
    print(f"[ERROR] Failed to import from pygame_ui: {e}")
    sys.exit(1)

try:
    from game_engine import GameEngine, GameMode as EngineGameMode
    print("[DEBUG] ✓ Imported from game_engine")
except Exception as e:
    print(f"[ERROR] Failed to import from game_engine: {e}")
    sys.exit(1)

print("[DEBUG] All imports successful")

class PygameGameSession:
    """Debug version of game session"""
    
    def __init__(self):
        print("[DEBUG] Initializing GameRenderer...")
        try:
            self.renderer = GameRenderer(width=1400, height=900)
            print("[DEBUG] ✓ GameRenderer created")
        except Exception as e:
            print(f"[ERROR] Failed to create GameRenderer: {e}")
            raise
        
        self.game_engine = None
        self.is_running = True
    
    def select_game_mode(self):
        """Show mode selection screen"""
        print("[DEBUG] Calling draw_start_screen()...")
        try:
            mode_name = self.renderer.draw_start_screen()
            print(f"[DEBUG] User selected: {mode_name}")
            
            # Map mode
            mode_map = {
                "CLASSIC": EngineGameMode.CLASSIC,
                "AI vs PLAYER": EngineGameMode.AI_VS_PLAYER,
                "CHAOS": EngineGameMode.CHAOS
            }
            
            if mode_name not in mode_map:
                print(f"[ERROR] Unknown mode: {mode_name}")
                print(f"[DEBUG] Available modes: {list(mode_map.keys())}")
                return EngineGameMode.CLASSIC, mode_name
            
            return mode_map[mode_name], mode_name
        except Exception as e:
            print(f"[ERROR] in select_game_mode: {e}")
            import traceback
            traceback.print_exc()
            raise
    
    def play_game(self):
        """Main game loop"""
        try:
            print("[DEBUG] Entering play_game()...")
            
            # Select mode
            print("[DEBUG] Step 1: Select game mode")
            engine_mode, mode_name = self.select_game_mode()
            print(f"[DEBUG] ✓ Mode selected: {mode_name} (engine mode: {engine_mode})")
            
            print(f"[DEBUG] GameEngine initialization starting...")
            # Create game engine
            self.game_engine = GameEngine(
                mode=engine_mode,
                use_rl=True,
                difficulty="medium",
                grid_size=10
            )
            print("[DEBUG] ✓ GameEngine created")
            
            print(f"[DEBUG] Done!")
            
        except Exception as e:
            print(f"[ERROR] in play_game: {e}")
            import traceback
            traceback.print_exc()

# Main
if __name__ == "__main__":
    print("[DEBUG] Creating PygameGameSession...")
    session = PygameGameSession()
    print("[DEBUG] ✓ Session created")
    
    print("[DEBUG] Calling play_game()...")
    session.play_game()
    
    print("[DEBUG] Done!")
