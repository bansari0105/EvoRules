"""
Reward Module for RL
Defines the reward function for rule adaptation
"""

class RewardCalculator:
    """
    Calculates rewards for the RL agent based on player performance
    Goal: Optimize rules to make the game challenging but fair
    """
    
    def __init__(self):
        self.target_efficiency = 0.7  # Target energy efficiency
        self.target_entropy = 0.5     # Target path diversity
        self.optimal_moves = 18       # Approximate optimal path length
    
    def calculate_reward(self, game_state, game_result):
        """
        Calculate reward based on game outcome and player behavior
        
        game_result: dict with keys:
            - 'success': bool (reached exit)
            - 'energy_used': int
            - 'moves_taken': int
            - 'time_taken': float
        """
        behavior = game_state.player.get_state_features()
        
        reward = 0.0
        
        # 1. Success reward (base reward for completing the game)
        if game_result['success']:
            reward += 100.0
            
            # Bonus for efficiency
            energy_efficiency = 1.0 - game_result['energy_used'] / 100.0
            efficiency_bonus = 50.0 * abs(energy_efficiency - self.target_efficiency)
            reward += max(0, 50.0 - efficiency_bonus)
            
            # Bonus for path quality (near optimal)
            moves_diff = abs(game_result['moves_taken'] - self.optimal_moves)
            path_bonus = max(0, 30.0 - moves_diff * 2.0)
            reward += path_bonus
            
        else:
            # Penalty for failure, but not too harsh
            reward -= 50.0
            
            # Partial credit for progress
            progress = (game_state.player.position[0] + game_state.player.position[1]) / 18.0
            reward += 20.0 * progress
        
        # 2. Engagement reward (diverse paths = good)
        entropy = behavior['path_entropy']
        entropy_reward = 20.0 * (1.0 - abs(entropy - self.target_entropy))
        reward += entropy_reward
        
        # 3. Penalty for excessive backtracking (too punishing)
        if behavior['backtrack_ratio'] > 0.3:
            reward -= 30.0 * (behavior['backtrack_ratio'] - 0.3)
        
        # 4. Penalty for spam/repetitive moves
        if behavior['repeat_ratio'] > 0.4:
            reward -= 20.0 * (behavior['repeat_ratio'] - 0.4)
        
        # 5. Time penalty (too slow = boring)
        if 'time_taken' in game_result:
            time_seconds = game_result['time_taken']
            if time_seconds > 300:  # 5 minutes
                reward -= 10.0
        
        # 6. Balance penalty (rules too easy or too hard)
        if game_result['success'] and game_result['moves_taken'] < 10:
            reward -= 30.0  # Too easy
        
        if not game_result['success'] and game_state.player.energy > 50:
            reward -= 20.0  # Failed but had plenty of energy = rules too harsh
        
        return reward
    
    def calculate_intermediate_reward(self, old_state, new_state, action_cost):
        """
        Calculate reward for a single step (for online learning)
        """
        reward = 0.0
        
        # Reward for moving closer to exit
        old_dist = abs(old_state.player.position[0] - 9) + abs(old_state.player.position[1] - 9)
        new_dist = abs(new_state.player.position[0] - 9) + abs(new_state.player.position[1] - 9)
        
        if new_dist < old_dist:
            reward += 1.0
        elif new_dist > old_dist:
            reward -= 0.5
        
        # Small penalty for energy use (encourage efficiency)
        reward -= action_cost * 0.1
        
        # Penalty for revisiting positions
        old_revisits = old_state.player.get_state_features()['max_revisits']
        new_revisits = new_state.player.get_state_features()['max_revisits']
        if new_revisits > old_revisits:
            reward -= 0.5
        
        return reward
    
    def get_reward_info(self, reward, game_result):
        """Return human-readable reward breakdown"""
        info = {
            'total_reward': reward,
            'success': game_result.get('success', False),
            'efficiency': game_result.get('energy_used', 0) / 100.0,
            'moves': game_result.get('moves_taken', 0)
        }
        return info