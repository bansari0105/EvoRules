"""
Player Module
Manages player state, movement, and behavior tracking
"""

import time
from collections import deque, Counter

class Player:
    def __init__(self, start_pos, initial_energy=100):
        self.position = start_pos
        self.energy = initial_energy
        self.initial_energy = initial_energy
        
        # Behavior tracking for RL state
        self.move_history = deque(maxlen=50)  # Last 50 moves
        self.position_history = deque(maxlen=100)  # Last 100 positions
        self.last_move_time = time.time()
        self.decision_times = deque(maxlen=20)  # Time between moves
        self.backtrack_count = 0
        self.repeated_moves = 0
        self.total_moves = 0
        
    def move(self, direction, cost=1):
        """
        Execute a move in the given direction
        direction: tuple (row_delta, col_delta)
        cost: energy cost of the move
        """
        current_time = time.time()
        decision_time = current_time - self.last_move_time
        self.decision_times.append(decision_time)
        self.last_move_time = current_time
        
        # Record move for tracking
        self.move_history.append(direction)
        self.position_history.append(self.position)
        
        # Update position
        new_pos = (self.position[0] + direction[0], self.position[1] + direction[1])
        
        # Check for backtracking
        if len(self.position_history) >= 2:
            if new_pos == self.position_history[-2]:
                self.backtrack_count += 1
        
        # Check for repeated moves
        if len(self.move_history) >= 2 and self.move_history[-1] == direction:
            self.repeated_moves += 1
        
        self.position = new_pos
        self.energy -= cost
        self.total_moves += 1
        
        return True
    
    def get_state_features(self):
        """
        Extract player behavior features for RL agent
        Returns a dictionary of normalized features
        """
        # Path entropy (how varied the moves are)
        if len(self.move_history) > 0:
            move_counts = Counter(self.move_history)
            total = len(self.move_history)
            entropy = -sum((count/total) * (count/total) for count in move_counts.values())
        else:
            entropy = 0.0
        
        # Move frequency (spam detection)
        avg_decision_time = sum(self.decision_times) / len(self.decision_times) if self.decision_times else 1.0
        
        # Position revisit frequency
        position_counts = Counter(self.position_history)
        max_revisits = max(position_counts.values()) if position_counts else 0
        
        # Backtracking ratio
        backtrack_ratio = self.backtrack_count / max(self.total_moves, 1)
        
        # Repeated move ratio
        repeat_ratio = self.repeated_moves / max(self.total_moves, 1)
        
        # Energy efficiency
        energy_ratio = self.energy / self.initial_energy
        
        return {
            'path_entropy': entropy,
            'avg_decision_time': min(avg_decision_time, 5.0),  # Cap at 5 seconds
            'max_revisits': min(max_revisits, 10),  # Cap at 10
            'backtrack_ratio': backtrack_ratio,
            'repeat_ratio': repeat_ratio,
            'energy_ratio': energy_ratio,
            'total_moves': min(self.total_moves / 100.0, 1.0),  # Normalize
            'position': self.position
        }
    
    def display_status(self):
        """Display player status"""
        print(f"\n🎮 Position: {self.position}")
        print(f"⚡ Energy: {self.energy}/{self.initial_energy}")
        print(f"📊 Moves: {self.total_moves}")
        print(f"🔄 Backtracks: {self.backtrack_count}")