"""
Rules Module
Defines the adaptive game rules controlled by RL agent
"""

import random
from collections import deque


class HiddenRules:
    """
    Rules that can be modified by the RL agent
    These control the cost and conditions of moves
    """
    
    def __init__(self, difficulty='medium'):
        # Base move costs (can be modified by RL)
        self.base_cost = 1
        self.move_costs = {
            'up': 1,      # (-1, 0)
            'down': 1,    # (1, 0)
            'left': 1,    # (0, -1)
            'right': 1    # (0, 1)
        }
        
        # Penalty parameters
        self.repetitive_move_penalty = 0  # Added cost for repeated moves
        self.backtrack_penalty = 0  # Added cost for backtracking
        
        # Conditional rules
        self.conditional_rules = {}  # e.g., {"up": "must_follow_right"}
        self.free_moves = {}  # Moves that cost 0 energy (limited use)
        
        # Probabilistic rules
        self.move_failure_probability = 0.0  # Chance a move fails
        self.repeated_path_failure_increase = 0.0  # Increase failure chance on repeated paths
        
        # Special abilities
        self.diagonal_enabled = False
        self.stand_still_refund = 0  # Energy refunded for standing still
        
        # Dynamic obstacles (moving walls)
        self.dynamic_obstacles = []  # List of (position, direction) for moving walls
        self.obstacle_move_rate = 0  # How often obstacles move (0.0 to 1.0)
        
        # Time-based rules
        self.time_based_rule_triggers = {}
        self.move_counter = 0
        
        # Tracking
        self.recent_moves = deque(maxlen=5)
        self.position_visit_count = {}
        
        # Difficulty level
        self.difficulty = difficulty
        self._apply_difficulty(difficulty)
    
    def _apply_difficulty(self, difficulty):
        """Apply difficulty presets"""
        presets = {
            'easy': {
                'move_costs': {'up': 1, 'down': 1, 'left': 1, 'right': 1},
                'repetitive_move_penalty': 0,
                'backtrack_penalty': 0,
                'move_failure_probability': 0.0,
                'obstacle_move_rate': 0.0
            },
            'medium': {
                'move_costs': {'up': 1, 'down': 1, 'left': 1, 'right': 1},
                'repetitive_move_penalty': 1,
                'backtrack_penalty': 1,
                'move_failure_probability': 0.05,
                'obstacle_move_rate': 0.1
            },
            'hard': {
                'move_costs': {'up': 1, 'down': 1, 'left': 2, 'right': 2},
                'repetitive_move_penalty': 2,
                'backtrack_penalty': 2,
                'move_failure_probability': 0.15,
                'obstacle_move_rate': 0.3
            }
        }
        
        if difficulty in presets:
            preset = presets[difficulty]
            self.move_costs.update(preset['move_costs'])
            self.repetitive_move_penalty = preset['repetitive_move_penalty']
            self.backtrack_penalty = preset['backtrack_penalty']
            self.move_failure_probability = preset['move_failure_probability']
            self.obstacle_move_rate = preset['obstacle_move_rate']
    
    def get_move_cost(self, direction, player_state):
        """
        Calculate the actual cost of a move based on current rules
        direction: tuple (row_delta, col_delta)
        player_state: dict with player behavior features
        """
        # Map direction to name
        dir_name = self._direction_to_name(direction)
        
        # Base cost
        cost = self.move_costs.get(dir_name, self.base_cost)
        
        # Add repetitive move penalty
        if len(self.recent_moves) > 0 and self.recent_moves[-1] == direction:
            cost += self.repetitive_move_penalty
        
        # Add backtrack penalty
        if len(self.recent_moves) >= 2:
            prev_dir = self.recent_moves[-1]
            if self._is_opposite(direction, prev_dir):
                cost += self.backtrack_penalty
        
        # Check conditional rules
        if dir_name in self.conditional_rules:
            if not self._check_conditional(dir_name):
                cost += 5  # High penalty for violating conditional
        
        # Check free move allowance
        if dir_name in self.free_moves and self.free_moves[dir_name] > 0:
            self.free_moves[dir_name] -= 1
            cost = 0
        
        return max(cost, 0)  # Cost can't be negative
    
    def check_move_success(self, position, direction, player_state):
        """
        Check if a move succeeds (for probabilistic rules)
        Returns True if move succeeds, False if it fails
        """
        base_failure = self.move_failure_probability
        
        # Increase failure chance for repeated positions
        visit_count = self.position_visit_count.get(position, 0)
        failure_prob = base_failure + (visit_count * self.repeated_path_failure_increase)
        failure_prob = min(failure_prob, 0.9)  # Cap at 90%
        
        return random.random() > failure_prob
    
    def update_tracking(self, position, direction):
        """Update internal tracking for rule evaluation"""
        self.recent_moves.append(direction)
        self.position_visit_count[position] = self.position_visit_count.get(position, 0) + 1
        self.move_counter += 1
    
    def update_dynamic_obstacles(self):
        """Move dynamic obstacles based on rules"""
        if self.obstacle_move_rate <= 0:
            return
        
        for i, (pos, direction) in enumerate(self.dynamic_obstacles):
            if random.random() < self.obstacle_move_rate:
                new_row = pos[0] + direction[0]
                new_col = pos[1] + direction[1]
                self.dynamic_obstacles[i] = ((new_row, new_col), direction)
    
    def _direction_to_name(self, direction):
        """Convert direction tuple to name"""
        mapping = {
            (-1, 0): 'up',
            (1, 0): 'down',
            (0, -1): 'left',
            (0, 1): 'right'
        }
        return mapping.get(direction, 'unknown')
    
    def _is_opposite(self, dir1, dir2):
        """Check if two directions are opposite"""
        return (dir1[0] == -dir2[0] and dir1[1] == -dir2[1])
    
    def _check_conditional(self, dir_name):
        """Check if conditional rule is satisfied"""
        condition = self.conditional_rules.get(dir_name)
        if not condition:
            return True
        
        # Example: "must_follow_right" means previous move must be right
        if condition == "must_follow_right":
            return len(self.recent_moves) > 0 and self._direction_to_name(self.recent_moves[-1]) == 'right'
        
        return True
    
    def apply_rl_parameters(self, params):
        """
        Apply rule parameters from RL agent
        params: dict with rule parameters
        """
        if 'move_costs' in params:
            self.move_costs.update(params['move_costs'])
        
        if 'repetitive_penalty' in params:
            self.repetitive_move_penalty = params['repetitive_penalty']
        
        if 'backtrack_penalty' in params:
            self.backtrack_penalty = params['backtrack_penalty']
        
        if 'failure_probability' in params:
            self.move_failure_probability = params['failure_probability']
        
        if 'repeated_path_failure' in params:
            self.repeated_path_failure_increase = params['repeated_path_failure']
        
        if 'diagonal_enabled' in params:
            self.diagonal_enabled = params['diagonal_enabled']
        
        if 'free_moves' in params:
            self.free_moves = params['free_moves']
        
        if 'obstacle_move_rate' in params:
            self.obstacle_move_rate = params['obstacle_move_rate']
    
    def adjust_difficulty(self, performance_ratio):
        """
        Dynamically adjust difficulty based on player performance
        performance_ratio: 0.0 (failing) to 1.0 (winning easily)
        """
        # If player is doing very well, increase difficulty
        if performance_ratio > 0.8:
            self.repetitive_move_penalty += 1
            self.backtrack_penalty += 1
            self.move_costs['right'] = min(self.move_costs['right'] + 1, 5)
            return "🎯 Game is getting harder!"
        
        # If player is struggling, decrease difficulty
        elif performance_ratio < 0.3:
            self.repetitive_move_penalty = max(0, self.repetitive_move_penalty - 1)
            self.backtrack_penalty = max(0, self.backtrack_penalty - 1)
            self.move_failure_probability = max(0, self.move_failure_probability - 0.05)
            return "💡 Game is getting easier!"
        
        return None
    
    def get_current_rules_summary(self):
        """Return a human-readable summary of current rules"""
        summary = []
        summary.append(f"Base costs: ↑{self.move_costs['up']} ↓{self.move_costs['down']} ←{self.move_costs['left']} →{self.move_costs['right']}")
        
        if self.repetitive_move_penalty > 0:
            summary.append(f"Repetitive move penalty: +{self.repetitive_move_penalty}")
        
        if self.backtrack_penalty > 0:
            summary.append(f"Backtrack penalty: +{self.backtrack_penalty}")
        
        if self.move_failure_probability > 0:
            summary.append(f"Move failure chance: {self.move_failure_probability*100:.1f}%")
        
        if self.obstacle_move_rate > 0:
            summary.append(f"Dynamic obstacles: ACTIVE ({self.obstacle_move_rate*100:.0f}%)")
        
        if self.diagonal_enabled:
            summary.append("Diagonal moves: ENABLED")
        
        if self.free_moves:
            summary.append(f"Free moves: {self.free_moves}")
        
        return "\n".join(summary) if summary else "Standard rules (all moves cost 1 energy)"