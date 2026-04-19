"""
Game Engine - Core game loop and mode management
Enhanced EvoRules game with multiple modes and AI support
"""

import sys
import time
import os
from enum import Enum

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game import (Player, HiddenRules, generate_maze, display_grid,
                  is_valid_position, is_wall, MazeGenerator)
from hints import get_hint, check_exit_reachable, bfs_pathfind
from rl import GameState, RewardCalculator, DQNAgent


class GameMode(Enum):
    """Supported game modes"""
    CLASSIC = "classic"
    AI_VS_PLAYER = "ai_vs_player"
    CHAOS = "chaos"


class GameEngine:
    """Enhanced game engine with mode support"""
    
    def __init__(self, mode=GameMode.CLASSIC, use_rl=True, difficulty='medium', grid_size=10):
        """
        Initialize game engine
        
        Args:
            mode: GameMode enum
            use_rl: Enable RL agent
            difficulty: 'easy', 'medium', 'hard'
            grid_size: Size of the grid
        """
        self.mode = mode
        self.use_rl = use_rl
        self.difficulty = difficulty
        self.grid_size = grid_size
        
        # Game state
        self.grid = None
        self.start_pos = (0, 0)
        self.exit_pos = None
        self.player = None
        self.ai_player = None
        self.rules = None
        self.game_state = None
        
        # RL components
        if use_rl:
            self.agent = DQNAgent(state_dim=18, action_dim=10)
            self.reward_calculator = RewardCalculator()
            try:
                self.agent.load_model('rl/model.json')
            except:
                print("🆕 Starting with new RL agent")
        
        # Timing and stats
        self.start_time = None
        self.game_count = 0
        self.game_history = []
        
        # Chaos mode timer
        self.rule_change_interval = 20  # Change rules every N moves
    
    def generate_new_maze(self, seed=None):
        """Generate a new procedural maze"""
        self.grid, self.start_pos, self.exit_pos = generate_maze(
            size=self.grid_size,
            difficulty=self.difficulty,
            seed=seed
        )
        print(f"✅ Generated {self.difficulty} maze ({self.grid_size}x{self.grid_size})")
    
    def initialize_game(self):
        """Initialize/reset game state"""
        # Generate maze if not already done
        if self.grid is None:
            self.generate_new_maze()
        
        # Create players
        self.player = Player(self.start_pos, initial_energy=100)
        
        if self.mode == GameMode.AI_VS_PLAYER:
            # Find a valid starting position for AI (different from player)
            ai_start_pos = self._find_ai_start_position()
            self.ai_player = Player(ai_start_pos, initial_energy=100)
        
        # Initialize rules
        self.rules = HiddenRules(difficulty=self.difficulty)
        self.game_state = GameState(self.player, self.rules, self.grid_size)
        
        # Apply RL selected rules
        if self.use_rl:
            state_vector = self.game_state.get_state_vector()
            action = self.agent.get_action(state_vector, mode='eval')
            rule_params = self.agent.get_rule_parameters(action)
            self.rules.apply_rl_parameters(rule_params)
            print(f"🤖 RL Agent selected: {self.agent.get_action_name(action)}")
        
        self.start_time = time.time()
        print("\n✅ Game initialized!")
    
    def _find_ai_start_position(self):
        """Find a valid starting position for the AI different from player"""
        start_row, start_col = self.start_pos
        
        # Try adjacent positions first
        directions = [
            (0, 1),   # RIGHT
            (1, 0),   # DOWN
            (0, -1),  # LEFT
            (-1, 0),  # UP
            (1, 1),   # DIAGONAL
            (-1, -1), # DIAGONAL
            (-1, 1),  # DIAGONAL
            (1, -1),  # DIAGONAL
        ]
        
        for dr, dc in directions:
            new_row = start_row + dr
            new_col = start_col + dc
            
            # Check if position is valid
            if (0 <= new_row < self.grid_size and 
                0 <= new_col < self.grid_size and 
                self.grid[new_row][new_col] != '#'):
                return (new_row, new_col)
        
        # Fallback: return player start position (should not happen)
        return self.start_pos
    
    def display_welcome(self):
        """Display welcome message"""
        mode_names = {
            GameMode.CLASSIC: "⚡ CLASSIC MODE",
            GameMode.AI_VS_PLAYER: "🤖 AI vs PLAYER",
            GameMode.CHAOS: "🌪️ CHAOS MODE"
        }
        
        print("\n" + "="*60)
        print("🎮 EVORULES - THE ADAPTIVE GRID GAME 🎮")
        print(f"Mode: {mode_names[self.mode]}")
        print("="*60)
        print("\n📖 OBJECTIVE:")
        print("   Reach the Exit (E) from Start (S) in the least moves!")
        print("\n🎮 CONTROLS:")
        print("   w = Move UP    ↑")
        print("   s = Move DOWN  ↓")
        print("   a = Move LEFT  ←")
        print("   d = Move RIGHT →")
        print("   h = Get HINT")
        print("   q = QUIT")
        print("\n⚡ RULES:")
        print("   Starting Energy: 100")
        print("   Each move costs energy (varies by rules)")
        print("   Rules evolve based on your performance!")
        if self.mode == GameMode.CHAOS:
            print("   🌪️ Chaos Mode: Rules change frequently!")
        print("\n" + "="*60)
    
    def check_path_exists(self):
        """Check if exit is reachable"""
        reachable, distance = check_exit_reachable(self.start_pos)
        if reachable:
            print(f"✅ Exit is reachable! Optimal path: {distance} moves")
            return distance
        else:
            print("⚠️  WARNING: Exit may not be reachable from current maze!")
            return None
    
    def get_player_input(self):
        """Get and validate player input"""
        valid_inputs = ['w', 'a', 's', 'd', 'h', 'q']
        
        while True:
            user_input = input("\n👉 Your move: ").lower().strip()
            
            if user_input in valid_inputs:
                return user_input
            else:
                print("❌ Invalid input! Use: w/a/s/d/h/q")
    
    def ai_get_action(self, ai_player):
        """AI uses BFS to find optimal path"""
        # Use specialized AI pathfinding with the actual grid
        found, next_move = self._ai_bfs_pathfind(ai_player.position, self.exit_pos)
        
        if not found or not next_move:
            # Random move if no path found
            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            next_move = directions[0]
        
        return next_move
    
    def _ai_bfs_pathfind(self, start, goal):
        """BFS pathfinding for AI using actual game grid"""
        from collections import deque
        
        if start == goal:
            return (True, None)
        
        queue = deque([(start, [start])])
        visited = {start}
        
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right
        
        while queue:
            current_pos, path = queue.popleft()
            
            for dr, dc in directions:
                new_row = current_pos[0] + dr
                new_col = current_pos[1] + dc
                new_pos = (new_row, new_col)
                
                # Check if valid move
                if not (0 <= new_row < self.grid_size and 0 <= new_col < self.grid_size):
                    continue
                if self.grid[new_row][new_col] == '#':
                    continue
                if new_pos in visited:
                    continue
                
                new_path = path + [new_pos]
                
                # Check if reached goal
                if new_pos == goal:
                    next_move = (new_path[1][0] - start[0], new_path[1][1] - start[1])
                    return (True, next_move)
                
                visited.add(new_pos)
                queue.append((new_pos, new_path))
        
        return (False, None)
    
    def process_move(self, player, direction_input, is_ai=False):
        """
        Process player movement
        Returns: (success, game_over, message)
        """
        # Map input to direction
        direction_map = {
            'w': (-1, 0),  # up
            's': (1, 0),   # down
            'a': (0, -1),  # left
            'd': (0, 1)    # right
        }
        
        direction = direction_map.get(direction_input)
        if not direction:
            return (False, False, "Invalid direction")
        
        # Calculate new position
        new_row = player.position[0] + direction[0]
        new_col = player.position[1] + direction[1]
        
        # Validate move
        if not is_valid_position(new_row, new_col, self.grid_size):
            return (False, False, "🚫 Cannot move outside the grid!")
        
        if is_wall(new_row, new_col, self.grid):
            return (False, False, "🚫 Cannot move through walls!")
        
        # Check move success (probabilistic rules)
        state_features = player.get_state_features()
        if not self.rules.check_move_success(player.position, direction, state_features):
            return (False, False, "💥 Move failed! (Probabilistic rule)")
        
        # Calculate move cost
        move_cost = self.rules.get_move_cost(direction, state_features)
        
        # Check if player has enough energy
        if player.energy < move_cost:
            return (False, True, f"❌ Not enough energy! Cost: {move_cost}, Available: {player.energy}")
        
        # Execute move
        player.move(direction, cost=move_cost)
        self.rules.update_tracking(player.position, direction)
        
        # Handle chaos mode rule changes
        if self.mode == GameMode.CHAOS:
            if player.total_moves % self.rule_change_interval == 0:
                self._chaos_rule_change()
        
        message = f"✅ Energy cost: {move_cost}" if not is_ai else f"🤖 AI Energy cost: {move_cost}"
        
        # Check win condition
        if player.position == self.exit_pos:
            return (True, True, "🎉 VICTORY!")
        
        # Check if out of energy
        if player.energy <= 0:
            return (True, True, "💀 Out of energy!")
        
        return (True, False, message)
    
    def _chaos_rule_change(self):
        """Apply random rule changes in chaos mode"""
        import random
        
        changes = [
            {"move_costs": {"right": 3}},
            {"repetitive_penalty": 2},
            {"backtrack_penalty": 2},
            {"failure_probability": 0.1},
            {"move_costs": {"down": 3}}
        ]
        
        new_rules = random.choice(changes)
        self.rules.apply_rl_parameters(new_rules)
        print(f"\n🌪️ CHAOS: Rules changed! {self.rules.get_current_rules_summary()}")
    
    def game_loop_classic_mode(self):
        """Game loop for classic mode"""
        game_over = False
        won = False
        rule_change_counter = 0
        
        while not game_over:
            # Display game state
            display_grid(self.player.position, self.grid)
            self.player.display_status()
            
            # Display current rules
            print("\n📋 Current Rules:")
            print(self.rules.get_current_rules_summary())
            
            # Get player input
            player_input = self.get_player_input()
            
            # Handle quit
            if player_input == 'q':
                print("\n👋 Thanks for playing!")
                return None
            
            # Handle hint
            if player_input == 'h':
                hint_msg, next_move = get_hint(self.player.position)
                print(f"\n{hint_msg}")
                continue
            
            # Process move
            success, game_over, message = self.process_move(self.player, player_input)
            print(f"\n{message}")
            
            # Dynamic difficulty adjustment
            rule_change_counter += 1
            if rule_change_counter >= 15:
                performance_ratio = min(self.player.total_moves / 50.0, 1.0)
                adjustment_msg = self.rules.adjust_difficulty(performance_ratio)
                if adjustment_msg:
                    print(f"\n{adjustment_msg}")
                rule_change_counter = 0
            
            # Check if won
            if game_over and self.player.position == self.exit_pos:
                won = True
        
        return self._get_game_result(won)
    
    def game_loop_ai_vs_player(self):
        """Game loop for AI vs Player mode"""
        game_over = False
        player_won = False
        ai_won = False
        
        while not game_over:
            # Display both players
            display_grid(self.player.position, self.grid, self.ai_player.position)
            
            print("\n🎮 PLAYER STATS:")
            self.player.display_status()
            print("\n🤖 AI STATS:")
            print(f"   Position: {self.ai_player.position}")
            print(f"   ⚡ Energy: {self.ai_player.energy}/100")
            print(f"   📊 Moves: {self.ai_player.total_moves}")
            
            # Get player input
            player_input = self.get_player_input()
            
            # Handle quit
            if player_input == 'q':
                print("\n👋 Thanks for playing!")
                return None
            
            # Handle hint
            if player_input == 'h':
                hint_msg, next_move = get_hint(self.player.position)
                print(f"\n{hint_msg}")
                continue
            
            # Process player move
            success, game_over, message = self.process_move(self.player, player_input, is_ai=False)
            print(f"\n{message}")
            
            if game_over:
                if self.player.position == self.exit_pos:
                    player_won = True
                break
            
            # AI move
            ai_action = self.ai_get_action(self.ai_player)
            ai_direction_map = {
                (-1, 0): 'w', (1, 0): 's', (0, -1): 'a', (0, 1): 'd'
            }
            ai_move = ai_direction_map.get(ai_action, 'w')
            
            success, game_over, message = self.process_move(self.ai_player, ai_move, is_ai=True)
            print(f"\n{message}")
            
            if game_over:
                if self.ai_player.position == self.exit_pos:
                    ai_won = True
                break
        
        # Display results
        print("\n" + "="*60)
        if player_won and not ai_won:
            print("🎉 YOU WIN! You beat the AI!")
        elif ai_won and not player_won:
            print("🤖 AI WINS! Better luck next time!")
        elif player_won and ai_won:
            if self.player.total_moves < self.ai_player.total_moves:
                print("🎉 YOU WIN! Beat the AI on move count!")
            else:
                print("🤖 AI WINS! More efficient path!")
        else:
            print("💀 Both failed!")
        print("="*60)
        
        return self._get_game_result(player_won)
    
    def game_loop_chaos_mode(self):
        """Game loop for chaos mode with frequent rule changes"""
        return self.game_loop_classic_mode()  # Uses same loop, chaos changes happen in process_move
    
    def game_loop(self):
        """Run appropriate game loop based on mode"""
        if self.mode == GameMode.CLASSIC:
            return self.game_loop_classic_mode()
        elif self.mode == GameMode.AI_VS_PLAYER:
            return self.game_loop_ai_vs_player()
        elif self.mode == GameMode.CHAOS:
            return self.game_loop_chaos_mode()
    
    def _get_game_result(self, won):
        """Compile game results"""
        time_taken = time.time() - self.start_time
        
        game_result = {
            'success': won,
            'energy_used': 100 - self.player.energy,
            'moves_taken': self.player.total_moves,
            'time_taken': time_taken,
            'mode': self.mode.value
        }
        
        # Display final stats
        print("\n" + "="*60)
        print("📊 GAME STATISTICS")
        print("="*60)
        print(f"Result: {'🎉 VICTORY' if won else '💀 DEFEAT'}")
        print(f"Moves: {self.player.total_moves}")
        print(f"Energy Used: {game_result['energy_used']}/100")
        print(f"Time: {time_taken:.1f}s")
        print(f"Backtracks: {self.player.backtrack_count}")
        print("="*60)
        
        self.game_history.append(game_result)
        return game_result
    
    def run(self):
        """Run the game session"""
        self.display_welcome()
        
        # Check if path exists
        optimal_moves = self.check_path_exists()
        
        input("\nPress ENTER to start...")
        
        # Initialize game
        self.initialize_game()
        
        # Run game loop
        result = self.game_loop()
        
        if not result:
            return  # Player quit
        
        # Train RL agent if enabled
        if result and self.use_rl:
            state_vector = self.game_state.get_state_vector()
            reward = self.reward_calculator.calculate_reward(self.game_state, result)
            
            print(f"\n🤖 RL Reward: {reward:.2f}")
            
            # Store experience and train
            self.agent.remember(state_vector, 0, reward, state_vector, True)
            self.agent.replay()
            
            # Save model periodically
            self.game_count += 1
            if self.game_count % 5 == 0:
                self.agent.save_model('rl/model.json')
        
        # Ask to play again
        play_again = input("\n🔄 Play again? (y/n): ").lower()
        if play_again == 'y':
            self.grid = None  # Generate new maze next time
            print("\n" + "="*60 + "\n")
            self.run()
        else:
            print("\n👋 Thanks for playing EvoRules!")
            if self.use_rl:
                self.agent.save_model('rl/model.json')
            
            # Print game history
            if self.game_history:
                print(f"\n📈 Played {len(self.game_history)} games")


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
