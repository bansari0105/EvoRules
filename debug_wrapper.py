#!/usr/bin/env python3
"""
Debug wrapper for pygame_game to show actual errors
"""
import sys
import traceback

print("=" * 60)
print("EVORULES PYGAME - DEBUG MODE")
print("=" * 60)

try:
    print("\n[1] Importing pygame...")
    import pygame
    print(f"    ✓ pygame {pygame.__version__}")
    
    print("\n[2] Importing pygame_ui...")
    from pygame_ui import GameRenderer, GameMode
    print("    ✓ pygame_ui imported")
    
    print("\n[3] Importing game_engine...")
    from game_engine import GameEngine, GameMode as EngineGameMode
    print("    ✓ game_engine imported")
    
    print("\n[4] Creating GameRenderer...")
    renderer = GameRenderer(width=1400, height=900)
    print("    ✓ GameRenderer created")
    
    print("\n[5] Calling draw_start_screen()...")
    print("    → Please select a mode using W/S or UP/DOWN, then press ENTER")
    print("    → Current implementation will wait for input...")
    
    mode_name = renderer.draw_start_screen()
    print(f"    ✓ Mode selected: {mode_name}")
    
    print("\n[6] Creating GameEngine...")
    game_engine = GameEngine(
        mode=EngineGameMode[mode_name.upper().replace(" vs ", "_").replace(" ", "_")],
        use_rl=True,
        difficulty="medium",
        grid_size=10
    )
    print("    ✓ GameEngine created")
    
    print("\n[7] Initializing game...")
    game_engine.initialize_game()
    print("    ✓ Game initialized")
    
    print("\n" + "=" * 60)
    print("SUCCESS - No errors detected!")
    print("=" * 60)
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print("\nFull traceback:")
    traceback.print_exc()
    sys.exit(1)
