"""
EvoRules - The Adaptive Grid Game
Main entry point - delegates to game_engine
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game_engine import GameEngine, GameMode


def main():
    """Main entry point"""
    print("\n🎮 EVORULES - The Adaptive Grid Game")
    print("="*60)
    
    # Game mode selection
    print("\n🎮 SELECT GAME MODE:")
    print("1. Classic Mode (evolving maze)")
    print("2. AI vs Player (race mode)")
    print("3. Chaos Mode (frequent rule changes)")
    
    mode_choice = input("\nChoose mode (1-3) [default: 1]: ").strip()
    
    mode_map = {
        '1': GameMode.CLASSIC,
        '2': GameMode.AI_VS_PLAYER,
        '3': GameMode.CHAOS,
        '': GameMode.CLASSIC
    }
    
    selected_mode = mode_map.get(mode_choice, GameMode.CLASSIC)
    
    # Difficulty selection
    print("\n⚡ SELECT DIFFICULTY:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    
    difficulty_choice = input("\nChoose difficulty (1-3) [default: 2]: ").strip()
    
    difficulty_map = {
        '1': 'easy',
        '2': 'medium',
        '3': 'hard',
        '': 'medium'
    }
    
    selected_difficulty = difficulty_map.get(difficulty_choice, 'medium')
    
    # RL mode
    use_rl = input("\nEnable RL-based adaptive rules? (y/n) [default: y]: ").lower()
    use_rl = use_rl != 'n'
    
    # Grid size
    grid_choice = input("\nGrid size (default 10): ").strip()
    grid_size = int(grid_choice) if grid_choice.isdigit() else 10
    
    # Create and run game
    game = GameEngine(
        mode=selected_mode,
        use_rl=use_rl,
        difficulty=selected_difficulty,
        grid_size=min(max(grid_size, 5), 20)  # Constrain to 5-20
    )
    game.run()


if __name__ == "__main__":
    main()
