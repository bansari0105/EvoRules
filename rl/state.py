"""
State Module for RL
Defines the state representation for the RL agent
"""

import numpy as np

class GameState:
    """
    Represents the game state for RL agent
    Combines grid info, player behavior, and current rules
    """
    
    def __init__(self, player, rules, grid_size=10):
        self.player = player
        self.rules = rules
        self.grid_size = grid_size
    
    def get_state_vector(self):
        """
        Convert game state to feature vector for RL
        Returns: numpy array of state features
        """
        # Player behavior features
        behavior = self.player.get_state_features()
        
        # Position features (normalized)
        pos_row = behavior['position'][0] / self.grid_size
        pos_col = behavior['position'][1] / self.grid_size
        
        # Current rule features
        rule_features = self._get_rule_features()
        
        # Combine all features
        state_vector = [
            pos_row,
            pos_col,
            behavior['energy_ratio'],
            behavior['path_entropy'],
            behavior['avg_decision_time'] / 5.0,  # Normalized
            behavior['max_revisits'] / 10.0,
            behavior['backtrack_ratio'],
            behavior['repeat_ratio'],
            behavior['total_moves'],
        ] + rule_features
        
        return np.array(state_vector, dtype=np.float32)
    
    def _get_rule_features(self):
        """Extract features from current rules"""
        rules = self.rules
        
        return [
            rules.move_costs['up'] / 10.0,
            rules.move_costs['down'] / 10.0,
            rules.move_costs['left'] / 10.0,
            rules.move_costs['right'] / 10.0,
            rules.repetitive_move_penalty / 10.0,
            rules.backtrack_penalty / 10.0,
            rules.move_failure_probability,
            rules.repeated_path_failure_increase,
            1.0 if rules.diagonal_enabled else 0.0
        ]
    
    def get_state_dimension(self):
        """Return the dimension of the state vector"""
        return 9 + 9  # 9 behavior features + 9 rule features = 18
    
    def get_state_info(self):
        """Return human-readable state information"""
        behavior = self.player.get_state_features()
        return {
            'position': behavior['position'],
            'energy': self.player.energy,
            'moves': self.player.total_moves,
            'entropy': behavior['path_entropy'],
            'backtracks': self.player.backtrack_count,
            'avg_decision_time': behavior['avg_decision_time']
        }