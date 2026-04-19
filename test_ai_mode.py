#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Test AI vs Player Mode Directly"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game_engine import GameEngine, GameMode

def test_ai_mode():
    """Test AI vs Player mode"""
    print("\n" + "="*60)
    print("🤖 TESTING AI vs PLAYER MODE")
    print("="*60 + "\n")
    
    # Create game engine with AI vs PLAYER mode
    engine = GameEngine(
        mode=GameMode.AI_VS_PLAYER,
        use_rl=True,
        difficulty='medium',
        grid_size=10
    )
    
    # Initialize
    engine.initialize_game()
    
    print(f"\n📊 Initial Positions:")
    print(f"  Player: {engine.player.position}")
    print(f"  AI: {engine.ai_player.position}")
    print(f"  Goal: {engine.exit_pos}")
    
    print(f"\n🔍 Grid Summary (first 3 rows):")
    for i in range(min(3, len(engine.grid))):
        print(f"  Row {i}: {engine.grid[i]}")
    
    # Simulate some AI moves
    print(f"\n🎮 Simulating 10 AI moves:\n")
    for move_num in range(10):
        old_pos = engine.ai_player.position
        ai_action = engine.ai_get_action(engine.ai_player)
        
        # Manually move AI like in the pygame code
        row, col = engine.ai_player.position
        dr, dc = ai_action
        new_row, new_col = row + dr, col + dc
        
        # Check if valid
        is_valid = (0 <= new_row < engine.grid_size and 
                    0 <= new_col < engine.grid_size and
                    engine.grid[new_row][new_col] != '#')
        
        if is_valid:
            engine.ai_player.position = (new_row, new_col)
            print(f"  Move {move_num+1}: {old_pos} → {engine.ai_player.position} ✓")
        else:
            if not (0 <= new_row < engine.grid_size and 0 <= new_col < engine.grid_size):
                print(f"  Move {move_num+1}: {old_pos} → OUT OF BOUNDS")
            else:
                print(f"  Move {move_num+1}: {old_pos} → WALL at ({new_row}, {new_col})")
    
    print(f"\n✅ Final AI position: {engine.ai_player.position}")

if __name__ == "__main__":
    test_ai_mode()
