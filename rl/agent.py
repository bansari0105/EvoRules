"""
RL Agent Module
Deep Q-Network (DQN) agent for adaptive rule learning
"""

import numpy as np
import random
from collections import deque
import json
import os

class DQNAgent:
    """
    DQN Agent that learns to adapt game rules
    Action space: Modify rule parameters
    """
    
    def __init__(self, state_dim=18, action_dim=10, learning_rate=0.001):
        self.state_dim = state_dim
        self.action_dim = action_dim
        self.learning_rate = learning_rate
        
        # Q-network (simplified - using numpy for demonstration)
        # In production, use PyTorch or TensorFlow
        self.q_table = {}  # State -> action values
        
        # Hyperparameters
        self.gamma = 0.95  # Discount factor
        self.epsilon = 1.0  # Exploration rate
        self.epsilon_min = 0.01
        self.epsilon_decay = 0.995
        
        # Experience replay
        self.memory = deque(maxlen=2000)
        self.batch_size = 32
        
        # Action space: different rule configurations
        self.action_space = self._define_action_space()
    
    def _define_action_space(self):
        """
        Define possible rule modifications
        Each action applies a different rule configuration
        """
        actions = [
            # Action 0: Standard rules
            {'name': 'standard', 'params': {}},
            
            # Action 1: Increase right move cost
            {'name': 'expensive_right', 'params': {'move_costs': {'right': 3}}},
            
            # Action 2: Penalize repetitive moves
            {'name': 'anti_spam', 'params': {'repetitive_penalty': 2}},
            
            # Action 3: Penalize backtracking
            {'name': 'no_backtrack', 'params': {'backtrack_penalty': 3}},
            
            # Action 4: Add move failure chance
            {'name': 'probabilistic', 'params': {'failure_probability': 0.15}},
            
            # Action 5: Increase repeated path failure
            {'name': 'path_memory', 'params': {'repeated_path_failure': 0.1}},
            
            # Action 6: Balanced difficulty
            {'name': 'balanced', 'params': {
                'repetitive_penalty': 1,
                'backtrack_penalty': 1,
                'move_costs': {'right': 2}
            }},
            
            # Action 7: High difficulty
            {'name': 'hard_mode', 'params': {
                'repetitive_penalty': 3,
                'backtrack_penalty': 2,
                'failure_probability': 0.2
            }},
            
            # Action 8: Free left moves (once)
            {'name': 'free_left', 'params': {'free_moves': {'left': 3}}},
            
            # Action 9: Adaptive difficulty
            {'name': 'adaptive', 'params': {
                'move_costs': {'right': 2, 'down': 2},
                'repetitive_penalty': 1
            }}
        ]
        return actions
    
    def get_action(self, state_vector, mode='train'):
        """
        Select action using epsilon-greedy policy
        mode: 'train' or 'eval'
        """
        state_key = self._state_to_key(state_vector)
        
        # Epsilon-greedy exploration
        if mode == 'train' and random.random() < self.epsilon:
            return random.randint(0, self.action_dim - 1)
        
        # Exploit: choose best action
        if state_key not in self.q_table:
            self.q_table[state_key] = np.zeros(self.action_dim)
        
        return np.argmax(self.q_table[state_key])
    
    def remember(self, state, action, reward, next_state, done):
        """Store experience in replay memory"""
        self.memory.append((state, action, reward, next_state, done))
    
    def replay(self):
        """
        Train the agent using experience replay
        """
        if len(self.memory) < self.batch_size:
            return
        
        # Sample batch
        batch = random.sample(self.memory, self.batch_size)
        
        for state, action, reward, next_state, done in batch:
            state_key = self._state_to_key(state)
            next_state_key = self._state_to_key(next_state)
            
            # Initialize Q-values if not exist
            if state_key not in self.q_table:
                self.q_table[state_key] = np.zeros(self.action_dim)
            if next_state_key not in self.q_table:
                self.q_table[next_state_key] = np.zeros(self.action_dim)
            
            # Q-learning update
            target = reward
            if not done:
                target += self.gamma * np.max(self.q_table[next_state_key])
            
            # Update Q-value
            current_q = self.q_table[state_key][action]
            self.q_table[state_key][action] = current_q + self.learning_rate * (target - current_q)
        
        # Decay epsilon
        if self.epsilon > self.epsilon_min:
            self.epsilon *= self.epsilon_decay
    
    def get_rule_parameters(self, action_idx):
        """
        Get rule parameters for the selected action
        """
        return self.action_space[action_idx]['params']
    
    def _state_to_key(self, state_vector):
        """Convert state vector to hashable key (discretize)"""
        # Discretize continuous state
        discretized = tuple(np.round(state_vector, 1))
        return discretized
    
    def save_model(self, filepath='rl/model.json'):
        """Save Q-table to file"""
        # Convert tuple keys to strings for JSON serialization
        serializable_q = {str(k): v.tolist() for k, v in self.q_table.items()}
        
        model_data = {
            'q_table': serializable_q,
            'epsilon': self.epsilon,
            'state_dim': self.state_dim,
            'action_dim': self.action_dim
        }
        
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w') as f:
            json.dump(model_data, f)
        
        print(f"✅ Model saved to {filepath}")
    
    def load_model(self, filepath='rl/model.json'):
        """Load Q-table from file"""
        if not os.path.exists(filepath):
            print(f"⚠️  No saved model found at {filepath}")
            return
        
        with open(filepath, 'r') as f:
            model_data = json.load(f)
        
        # Convert string keys back to tuples
        self.q_table = {eval(k): np.array(v) for k, v in model_data['q_table'].items()}
        self.epsilon = model_data['epsilon']
        
        print(f"✅ Model loaded from {filepath}")
    
    def get_action_name(self, action_idx):
        """Get human-readable action name"""
        return self.action_space[action_idx]['name']