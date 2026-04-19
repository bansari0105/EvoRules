# -*- coding: utf-8 -*-
"""
Interactive Demo Script for EVORULES
Demonstrates all system features with automated examples
"""

import sys
import os
import time

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Handle UTF-8 encoding on Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from game import (Player, HiddenRules, generate_maze, 
                  display_grid, is_valid_position, is_wall)
from hints import bfs_pathfind, get_hint, check_exit_reachable
from rl import GameState, RewardCalculator, DQNAgent


def demo_maze_generation():
    """Demonstrate procedural maze generation"""
    print("\n" + "="*60)
    print("🎯 DEMO 1: PROCEDURAL MAZE GENERATION")
    print("="*60)
    
    print("\n📌 Generating mazes with different difficulty levels...\n")
    
    for difficulty in ['easy', 'medium', 'hard']:
        grid, start, exit_pos = generate_maze(size=10, difficulty=difficulty)
        
        # Count walls
        walls = sum(row.count('#') for row in grid)
        print(f"\n{difficulty.upper()} Maze:")
        print(f"  Grid size: 10x10")
        print(f"  Walls: {walls}/100 ({walls}%)")
        print(f"  Start: {start}, Exit: {exit_pos}")
        
        # Check solvability
        reachable, distance = check_exit_reachable(start)
        if reachable:
            print(f"  ✅ Solvable! Optimal path: {distance} moves")
        else:
            print(f"  ⚠️  Not solvable")
        
        # Display part of maze
        print(f"\n  Maze preview:")
        for row in range(min(5, len(grid))):
            line = "  "
            for col in range(min(10, len(grid[row]))):
                cell = grid[row][col]
                if cell == '#':
                    line += "█ "
                elif cell == 'S':
                    line += "S "
                elif cell == 'E':
                    line += "E "
                else:
                    line += ". "
            print(line)
        print("  ...")


def demo_player_system():
    """Demonstrate player tracking and behavior"""
    print("\n" + "="*60)
    print("👤 DEMO 2: PLAYER SYSTEM & BEHAVIOR TRACKING")
    print("="*60)
    
    print("\n📌 Creating a player and tracking behavior...\n")
    
    player = Player((0, 0), initial_energy=100)
    
    # Make some moves
    moves = [(1, 0), (1, 0), (0, 1), (-1, 0), (0, 1), (1, 0), (1, 0)]
    
    for i, move in enumerate(moves):
        player.move(move, cost=1)
        print(f"Move {i+1}: Moved to {player.position}, Energy: {player.energy}")
    
    # Display features
    features = player.get_state_features()
    
    print("\n📊 Player Features:")
    print(f"  Position: {features['position']}")
    print(f"  Energy ratio: {features['energy_ratio']:.2f}")
    print(f"  Path entropy: {features['path_entropy']:.2f}")
    print(f"  Total moves: {player.total_moves}")
    print(f"  Backtracks: {player.backtrack_count}")
    print(f"  Backtrack ratio: {features['backtrack_ratio']:.2f}")
    print(f"  Move repetition ratio: {features['repeat_ratio']:.2f}")


def demo_rule_engine():
    """Demonstrate adaptive rule system"""
    print("\n" + "="*60)
    print("⚙️  DEMO 3: ADAPTIVE RULE ENGINE")
    print("="*60)
    
    print("\nDefaults:")
    rules = HiddenRules()
    print(rules.get_current_rules_summary())
    
    print("\n" + "-"*40)
    print("\nApplying penalties for backtracking...")
    rules.apply_rl_parameters({
        'backtrack_penalty': 2,
        'repetitive_penalty': 1
    })
    print(rules.get_current_rules_summary())
    
    print("\n" + "-"*40)
    print("\nApplying probabilistic rules...")
    rules.apply_rl_parameters({
        'failure_probability': 0.1,
        'move_failure_probability': 0.1
    })
    print(rules.get_current_rules_summary())
    
    print("\n" + "-"*40)
    print("\nDynamic Difficulty Adjustment:")
    
    # Simulate strong performance
    print("\nAdjusting for STRONG player performance...")
    msg = rules.adjust_difficulty(0.85)
    print(f"  {msg}")
    print(rules.get_current_rules_summary())
    
    # Create new rules and simulate weak performance
    rules = HiddenRules(difficulty='hard')
    print("\nAdjusting for WEAK player performance...")
    msg = rules.adjust_difficulty(0.25)
    print(f"  {msg}")
    print(rules.get_current_rules_summary())


def demo_pathfinding():
    """Demonstrate hint system and pathfinding"""
    print("\n" + "="*60)
    print("🗺️  DEMO 4: PATHFINDING & HINT SYSTEM")
    print("="*60)
    
    print("\nFinding path from (0,0) to (9,9)...\n")
    
    found, next_move, path, distance = bfs_pathfind((0, 0), (9, 9), 10)
    
    if found:
        print(f"✅ Path found!")
        print(f"  Distance: {distance} moves")
        print(f"  First direction: {next_move}")
        print(f"  Path preview (first 5 cells): {path[:5]}")
        
        # Get hint from actual function
        grid, _, _ = generate_maze(10, 'medium')
        hint, _ = get_hint((0, 0))
        print(f"\n  Hint example: {hint}")
    else:
        print("❌ No path found")


def demo_rl_agent():
    """Demonstrate RL agent capabilities"""
    print("\n" + "="*60)
    print("🤖 DEMO 5: REINFORCEMENT LEARNING AGENT")
    print("="*60)
    
    print("\n📌 Creating DQN Agent...\n")
    
    agent = DQNAgent(state_dim=18, action_dim=10)
    
    print(f"Agent Configuration:")
    print(f"  State dimension: {agent.state_dim}")
    print(f"  Action dimension: {agent.action_dim}")
    print(f"  Learning rate: {agent.learning_rate}")
    print(f"  Epsilon (exploration): {agent.epsilon:.2f}")
    
    print(f"\n📋 Available Rule Actions:")
    print(f"  {'-'*40}")
    
    for i, action in enumerate(agent.action_space[:5]):
        print(f"  Action {i}: {action['name']}")
        params = action['params']
        if 'move_costs' in params:
            print(f"    Move costs: {params['move_costs']}")
        if 'repetitive_penalty' in params:
            print(f"    Repetitive penalty: {params['repetitive_penalty']}")
    
    print(f"  ... (5 more actions available)")
    
    print("\n🧠 Testing action selection:")
    import numpy as np
    
    for i in range(3):
        state = np.random.rand(18)
        action = agent.get_action(state, mode='eval')
        action_name = agent.get_action_name(action)
        print(f"  State {i+1} → Selected action: {action_name}")


def demo_game_state():
    """Demonstrate game state representation"""
    print("\n" + "="*60)
    print("🎮 DEMO 6: GAME STATE REPRESENTATION")
    print("="*60)
    
    print("\n📌 Creating game state and extracting features...\n")
    
    # Create player and rules
    player = Player((2, 2), initial_energy=100)
    for _ in range(10):
        player.move((1, 0), cost=1)
        player.move((0, 1), cost=1)
    
    rules = HiddenRules(difficulty='medium')
    
    # Create game state
    game_state = GameState(player, rules, grid_size=10)
    
    # Get state vector
    state_vector = game_state.get_state_vector()
    
    print(f"State Vector (length {len(state_vector)}):")
    print(f"  {state_vector[:5]}...  (showing first 5)")
    
    # Get state info
    state_info = game_state.get_state_info()
    print(f"\nState Information:")
    for key, value in state_info.items():
        if isinstance(value, float):
            print(f"  {key}: {value:.2f}")
        else:
            print(f"  {key}: {value}")


def demo_reward_system():
    """Demonstrate reward calculation"""
    print("\n" + "="*60)
    print("🏆 DEMO 7: REWARD SYSTEM")
    print("="*60)
    
    print("\n📌 Calculating rewards for different outcomes...\n")
    
    calc = RewardCalculator()
    
    # Create game state
    player = Player((0, 0), initial_energy=100)
    rules = HiddenRules()
    game_state = GameState(player, rules)
    
    # Scenario 1: Victory with good performance
    print("Scenario 1: VICTORY with good performance")
    result1 = {
        'success': True,
        'energy_used': 25,
        'moves_taken': 20,
        'time_taken': 45.0
    }
    reward1 = calc.calculate_reward(game_state, result1)
    print(f"  Result: {result1}")
    print(f"  Reward: {reward1:.1f}")
    
    # Scenario 2: Defeat
    print("\nScenario 2: DEFEAT with energy exhaustion")
    result2 = {
        'success': False,
        'energy_used': 100,
        'moves_taken': 40,
        'time_taken': 120.0
    }
    reward2 = calc.calculate_reward(game_state, result2)
    print(f"  Result: {result2}")
    print(f"  Reward: {reward2:.1f}")
    
    # Scenario 3: Victory but inefficient
    print("\nScenario 3: VICTORY but very inefficient")
    result3 = {
        'success': True,
        'energy_used': 99,
        'moves_taken': 95,
        'time_taken': 300.0
    }
    reward3 = calc.calculate_reward(game_state, result3)
    print(f"  Result: {result3}")
    print(f"  Reward: {reward3:.1f}")


def demo_complete_game():
    """Demonstrate a complete game session (automated)"""
    print("\n" + "="*60)
    print("🎮 DEMO 8: COMPLETE GAME SESSION (AUTOMATED)")
    print("="*60)
    
    print("\n📌 Running an automated game session...\n")
    
    # Create game state
    grid, start, exit_pos = generate_maze(10, 'easy')
    player = Player(start, initial_energy=50)
    rules = HiddenRules(difficulty='easy')
    
    print(f"Maze Configuration:")
    print(f"  Start: {start}")
    print(f"  Exit: {exit_pos}")
    print(f"  Initial Energy: {player.energy}")
    
    # Display initial grid
    print(f"\nInitial Grid:")
    display_grid(player.position, grid)
    
    # Automated play using BFS
    print("\n🤖 AI Agent Playing (using optimal path)...")
    moves = 0
    found, _, path, distance = bfs_pathfind(start, exit_pos, 10)
    
    if found and len(path) > 1:
        print(f"Optimal path found: {distance} moves\n")
        
        for i in range(1, min(len(path), 8)):
            target = path[i]
            move = (target[0] - player.position[0], target[1] - player.position[1])
            
            if is_valid_position(target[0], target[1], 10) and not is_wall(target[0], target[1], grid):
                cost = rules.get_move_cost(move, player.get_state_features())
                player.move(move, cost=cost)
                moves += 1
                
                print(f"Move {moves}: Moving to {player.position}, Energy: {player.energy}")
                
                if player.position == exit_pos:
                    print(f"\n✅ SUCCESS! Reached exit in {moves} moves!")
                    break
    
    # Final stats
    print(f"\n📊 Final Statistics:")
    print(f"  Moves taken: {player.total_moves}")
    print(f"  Energy used: {100 - player.energy}")
    print(f"  Backtracks: {player.backtrack_count}")


def main():
    """Run all demos"""
    print("\n" + "="*60)
    print("🎮 EVORULES - INTERACTIVE DEMO SUITE 🎮")
    print("="*60)
    
    demos = [
        ("Procedural Maze Generation", demo_maze_generation),
        ("Player System & Tracking", demo_player_system),
        ("Adaptive Rule Engine", demo_rule_engine),
        ("Pathfinding & Hints", demo_pathfinding),
        ("RL Agent", demo_rl_agent),
        ("Game State Representation", demo_game_state),
        ("Reward System", demo_reward_system),
        ("Complete Game Session", demo_complete_game)
    ]
    
    print("\n🎯 SELECT DEMO TO RUN:")
    for i, (name, _) in enumerate(demos, 1):
        print(f"  {i}. {name}")
    print(f"  {len(demos)+1}. Run ALL demos")
    print(f"  0. Exit")
    
    choice = input("\nEnter your choice (0-9): ").strip()
    
    if choice == '0':
        print("\n👋 Exiting demo...")
        return
    
    try:
        choice_num = int(choice)
        
        if choice_num == len(demos) + 1:
            # Run all
            for name, demo_func in demos:
                demo_func()
                input(f"\n(Press ENTER to continue to next demo...)")
        elif 1 <= choice_num <= len(demos):
            # Run specific demo
            demos[choice_num - 1][1]()
        else:
            print("❌ Invalid choice")
    except ValueError:
        print("❌ Invalid input")
    
    print("\n" + "="*60)
    print("👋 Thanks for exploring EVORULES!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
    
    print("\n✅ Demo 2 Complete!")
    input("Press ENTER to continue...")

def demo_adaptive_rules():
    """Demo 3: Adaptive rules with RL"""
    print("\n" + "="*60)
    print("DEMO 3: Adaptive Rules with RL")
    print("="*60)
    
    # Create RL agent
    agent = DQNAgent(state_dim=18, action_dim=10)
    
    print("\nAvailable rule configurations:")
    for i, action in enumerate(agent.action_space):
        print(f"  {i}. {action['name']}")
    
    # Test different rule configs
    configs_to_test = [0, 1, 6]  # Standard, Expensive Right, Balanced
    
    for config_idx in configs_to_test:
        print(f"\n--- Testing: {agent.get_action_name(config_idx)} ---")
        
        player = Player(START, initial_energy=100)
        rules = HiddenRules()
        
        # Apply rule config
        params = agent.get_rule_parameters(config_idx)
        rules.apply_rl_parameters(params)
        
        print("Rules:")
        print(rules.get_current_rules_summary())
        
        # Test move costs
        print("\nMove costs from START:")
        directions = {
            'UP': (-1, 0),
            'DOWN': (1, 0),
            'LEFT': (0, -1),
            'RIGHT': (0, 1)
        }
        
        for name, direction in directions.items():
            cost = rules.get_move_cost(direction, player.get_state_features())
            print(f"  {name}: {cost} energy")
        
        time.sleep(1.5)
    
    print("\n✅ Demo 3 Complete!")
    input("Press ENTER to continue...")

def demo_rl_learning():
    """Demo 4: RL learning process"""
    print("\n" + "="*60)
    print("DEMO 4: RL Learning Process")
    print("="*60)
    
    agent = DQNAgent(state_dim=18, action_dim=10)
    reward_calc = RewardCalculator()
    
    print("\nSimulating game outcomes and learning...")
    print("(Training agent on 5 simulated games)")
    
    for game_num in range(1, 6):
        print(f"\n--- Game {game_num} ---")
        
        # Create game state
        player = Player(START, initial_energy=100)
        rules = HiddenRules()
        game_state = GameState(player, rules)
        
        # Agent selects action
        state_vector = game_state.get_state_vector()
        action = agent.get_action(state_vector, mode='train')
        
        print(f"Agent selected: {agent.get_action_name(action)}")
        print(f"Exploration rate (epsilon): {agent.epsilon:.3f}")
        
        # Simulate game result
        import random
        success = random.choice([True, True, False])  # 66% win rate
        
        game_result = {
            'success': success,
            'energy_used': random.randint(20, 60),
            'moves_taken': random.randint(18, 35),
            'time_taken': random.uniform(30, 120)
        }
        
        # Calculate reward
        reward = reward_calc.calculate_reward(game_state, game_result)
        
        print(f"Game result: {'WIN ✅' if success else 'LOSE ❌'}")
        print(f"Reward: {reward:.2f}")
        
        # Store and learn
        agent.remember(state_vector, action, reward, state_vector, True)
        agent.replay()
        
        time.sleep(1)
    
    print(f"\nFinal exploration rate: {agent.epsilon:.3f}")
    print(f"Q-table size: {len(agent.q_table)} states")
    
    print("\n✅ Demo 4 Complete!")
    input("Press ENTER to continue...")

def demo_full_game_simulation():
    """Demo 5: Full automated game"""
    print("\n" + "="*60)
    print("DEMO 5: Automated Full Game Playthrough")
    print("="*60)
    
    player = Player(START, initial_energy=100)
    rules = HiddenRules()
    
    print("\nStarting automated game using BFS hints...")
    display_grid(player.position)
    player.display_status()
    
    moves_made = 0
    max_moves = 50
    
    while player.position != EXIT and player.energy > 0 and moves_made < max_moves:
        # Get hint
        hint_msg, next_move = get_hint(player.position)
        
        if next_move is None:
            print("No path found!")
            break
        
        # Calculate cost and move
        cost = rules.get_move_cost(next_move, player.get_state_features())
        
        if player.energy < cost:
            print("Not enough energy!")
            break
        
        player.move(next_move, cost)
        rules.update_tracking(player.position, next_move)
        moves_made += 1
        
        # Display every 5 moves
        if moves_made % 5 == 0:
            print(f"\nAfter {moves_made} moves:")
            display_grid(player.position)
            player.display_status()
            time.sleep(1)
    
    print("\n" + "="*60)
    print("FINAL STATE")
    print("="*60)
    display_grid(player.position)
    player.display_status()
    
    if player.position == EXIT:
        print("\n🎉 SUCCESS! Reached the exit!")
    else:
        print("\n💀 FAILED! Did not reach exit.")
    
    print(f"\nTotal moves: {moves_made}")
    print(f"Energy used: {100 - player.energy}")
    print(f"Backtracks: {player.backtrack_count}")
    
    print("\n✅ Demo 5 Complete!")

def run_all_demos():
    """Run all demos"""
    print("\n" + "="*70)
    print("🎮 EVORULES - COMPREHENSIVE DEMO")
    print("="*70)
    print("\nThis demo will showcase:")
    print("  1. Procedural Maze Generation")
    print("  2. Player System & Tracking")
    print("  3. Adaptive Rule Engine")
    print("  4. Pathfinding & Hints")
    print("  5. RL Agent Features")
    print("  6. Game State Representation")
    print("  7. Reward System")
    print("  8. Complete Game Session")
    print("\nEach demo can be skipped by pressing CTRL+C")
    print("="*70)
    
    input("\nPress ENTER to start demos...")
    
    demos = [
        demo_maze_generation,
        demo_player_system,
        demo_rule_engine,
        demo_pathfinding,
        demo_rl_agent,
        demo_game_state,
        demo_reward_system,
        demo_complete_game
    ]
    
    for demo in demos:
        try:
            demo()
        except KeyboardInterrupt:
            print("\n\n⏭️  Skipping to next demo...")
            continue
    
    print("\n" + "="*70)
    print("🎉 ALL DEMOS COMPLETE!")
    print("="*70)
    print("\nYou've seen:")
    print("  ✅ Procedural maze generation with multiple difficulty levels")
    print("  ✅ Player tracking and behavioral metrics")
    print("  ✅ Adaptive rules and difficulty adjustment")
    print("  ✅ BFS-based optimal pathfinding")
    print("  ✅ RL agent learning from gameplay")
    print("  ✅ Game state representation (18D vectors)")
    print("  ✅ Reward calculation system")
    print("  ✅ Complete automated game playthrough")
    print("\nReady to play? Run: python main.py")
    print("="*70)

if __name__ == "__main__":
    try:
        run_all_demos()
    except KeyboardInterrupt:
        print("\n\n👋 Demo interrupted. Thanks for watching!")
    except Exception as e:
        print(f"\n❌ Error during demo: {e}")
        import traceback
        traceback.print_exc()