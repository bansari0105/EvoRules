"""
Flask API Server for EvoRules Frontend
Bridges the beautiful UI with your Python game logic
"""

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game import Player, HiddenRules, GRID, START, EXIT, is_valid_position, is_wall
from hints import get_hint, check_exit_reachable
from rl import GameState, RewardCalculator, DQNAgent

app = Flask(__name__, static_folder='frontend')
CORS(app)

# Game sessions storage
game_sessions = {}

class GameSession:
    """Manages a single game session"""
    def __init__(self, session_id, use_rl=True):
        self.session_id = session_id
        self.player = Player(START, initial_energy=100)
        self.rules = HiddenRules()
        self.game_state = GameState(self.player, self.rules)
        self.use_rl = use_rl
        self.game_over = False
        self.won = False
        
        if use_rl:
            self.agent = DQNAgent(state_dim=18, action_dim=10)
            self.reward_calculator = RewardCalculator()
            try:
                self.agent.load_model('rl_model.json')
            except:
                print("Starting with new RL agent")
            
            # Apply RL rules
            state_vector = self.game_state.get_state_vector()
            action = self.agent.get_action(state_vector, mode='eval')
            rule_params = self.agent.get_rule_parameters(action)
            self.rules.apply_rl_parameters(rule_params)
    
    def get_state(self):
        """Return current game state"""
        return {
            'position': self.player.position,
            'energy': self.player.energy,
            'moves': self.player.total_moves,
            'backtracks': self.player.backtrack_count,
            'game_over': self.game_over,
            'won': self.won,
            'grid': GRID,
            'rules': self.rules.get_current_rules_summary()
        }
    
    def move(self, direction):
        """Process a move"""
        if self.game_over:
            return {'success': False, 'message': 'Game is over'}
        
        direction_map = {
            'up': (-1, 0),
            'down': (1, 0),
            'left': (0, -1),
            'right': (0, 1)
        }
        
        if direction not in direction_map:
            return {'success': False, 'message': 'Invalid direction'}
        
        dir_vector = direction_map[direction]
        new_row = self.player.position[0] + dir_vector[0]
        new_col = self.player.position[1] + dir_vector[1]
        
        # Validate move
        if not is_valid_position(new_row, new_col):
            return {'success': False, 'message': 'Cannot move outside grid'}
        
        if is_wall(new_row, new_col):
            return {'success': False, 'message': 'Cannot move through walls'}
        
        # Check probabilistic success
        state_features = self.player.get_state_features()
        if not self.rules.check_move_success(self.player.position, dir_vector, state_features):
            return {'success': False, 'message': 'Move failed (probabilistic rule)'}
        
        # Calculate cost
        move_cost = self.rules.get_move_cost(dir_vector, state_features)
        
        if self.player.energy < move_cost:
            self.game_over = True
            self.won = False
            return {
                'success': False,
                'message': 'Out of energy! Game Over.',
                'game_over': True,
                'won': False
            }
        
        # Execute move
        self.player.move(dir_vector, cost=move_cost)
        self.rules.update_tracking(self.player.position, dir_vector)
        
        # Check win
        if self.player.position == EXIT:
            self.game_over = True
            self.won = True
            return {
                'success': True,
                'message': f'Victory! Cost: {move_cost} energy',
                'cost': move_cost,
                'game_over': True,
                'won': True,
                'state': self.get_state()
            }
        
        # Check energy
        if self.player.energy <= 0:
            self.game_over = True
            self.won = False
            return {
                'success': True,
                'message': 'Out of energy! Game Over.',
                'cost': move_cost,
                'game_over': True,
                'won': False,
                'state': self.get_state()
            }
        
        return {
            'success': True,
            'message': f'Moved {direction}',
            'cost': move_cost,
            'state': self.get_state()
        }
    
    def get_hint(self):
        """Get hint for next move"""
        hint_msg, next_move = get_hint(self.player.position)
        
        direction_map = {
            (-1, 0): 'up',
            (1, 0): 'down',
            (0, -1): 'left',
            (0, 1): 'right'
        }
        
        return {
            'hint': hint_msg,
            'next_direction': direction_map.get(next_move, None) if next_move else None
        }

# API Routes
@app.route('/')
def index():
    """Serve the frontend"""
    return send_from_directory('frontend', 'index.html')

@app.route('/api/game/new', methods=['POST'])
def new_game():
    """Create a new game session"""
    data = request.json or {}
    session_id = data.get('session_id', 'default')
    use_rl = data.get('use_rl', True)
    
    game_sessions[session_id] = GameSession(session_id, use_rl)
    
    return jsonify({
        'success': True,
        'session_id': session_id,
        'state': game_sessions[session_id].get_state()
    })

@app.route('/api/game/<session_id>/state', methods=['GET'])
def get_state(session_id):
    """Get current game state"""
    if session_id not in game_sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    return jsonify(game_sessions[session_id].get_state())

@app.route('/api/game/<session_id>/move', methods=['POST'])
def make_move(session_id):
    """Make a move"""
    if session_id not in game_sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    data = request.json
    direction = data.get('direction')
    
    if not direction:
        return jsonify({'error': 'Direction required'}), 400
    
    result = game_sessions[session_id].move(direction)
    return jsonify(result)

@app.route('/api/game/<session_id>/hint', methods=['GET'])
def get_game_hint(session_id):
    """Get hint"""
    if session_id not in game_sessions:
        return jsonify({'error': 'Session not found'}), 404
    
    hint_data = game_sessions[session_id].get_hint()
    return jsonify(hint_data)

@app.route('/api/game/<session_id>/reset', methods=['POST'])
def reset_game(session_id):
    """Reset game"""
    data = request.json or {}
    use_rl = data.get('use_rl', True)
    
    game_sessions[session_id] = GameSession(session_id, use_rl)
    
    return jsonify({
        'success': True,
        'state': game_sessions[session_id].get_state()
    })

@app.route('/api/grid', methods=['GET'])
def get_grid():
    """Get grid layout"""
    return jsonify({
        'grid': GRID,
        'start': START,
        'exit': EXIT,
        'size': 10
    })

@app.route('/api/pathfinding/check', methods=['POST'])
def check_path():
    """Check if exit is reachable"""
    data = request.json
    start_pos = tuple(data.get('start', START))
    
    reachable, distance = check_exit_reachable(start_pos)
    
    return jsonify({
        'reachable': reachable,
        'distance': distance
    })

if __name__ == '__main__':
    print("🎮 EvoRules API Server Starting...")
    print("📡 API: http://localhost:5000/api")
    print("🌐 Frontend: http://localhost:5000")
    print("="*50)
    app.run(debug=True, host='0.0.0.0', port=5000)