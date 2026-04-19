"""
Comprehensive Test Suite for EVORULES
Unit tests for all game modules
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game import Player, HiddenRules, generate_maze, is_valid_position, is_wall, MazeGenerator
from hints import bfs_pathfind, get_hint, check_exit_reachable
from rl import GameState, RewardCalculator, DQNAgent


class TestMazeGeneration(unittest.TestCase):
    def test_maze_generator_creates_valid_grid(self):
        generator = MazeGenerator(size=10, difficulty='medium')
        grid = generator.generate()
        self.assertEqual(len(grid), 10)
        self.assertTrue(all(len(row) == 10 for row in grid))
    
    def test_maze_has_start_and_exit(self):
        generator = MazeGenerator(size=10, difficulty='medium')
        grid = generator.generate()
        self.assertEqual(grid[0][0], 'S')
        self.assertEqual(grid[9][9], 'E')
    
    def test_maze_is_solvable(self):
        generator = MazeGenerator(size=10, difficulty='medium')
        for _ in range(3):
            grid = generator.generate()
            found, _, _, _ = bfs_pathfind((0, 0), (9, 9), 10)
            self.assertTrue(found)
    
    def test_different_difficulties(self):
        easy_gen = MazeGenerator(size=10, difficulty='easy', seed=42)
        hard_gen = MazeGenerator(size=10, difficulty='hard', seed=42)
        easy_grid = easy_gen.generate()
        hard_grid = hard_gen.generate()
        easy_walls = sum(row.count('#') for row in easy_grid)
        hard_walls = sum(row.count('#') for row in hard_grid)
        self.assertLess(easy_walls, hard_walls)


class TestPlayerSystem(unittest.TestCase):
    def test_player_initialization(self):
        player = Player((0, 0), initial_energy=100)
        self.assertEqual(player.position, (0, 0))
        self.assertEqual(player.energy, 100)
        self.assertEqual(player.total_moves, 0)
    
    def test_player_movement(self):
        player = Player((0, 0), initial_energy=100)
        player.move((1, 0), cost=1)
        self.assertEqual(player.position, (1, 0))
        self.assertEqual(player.energy, 99)
        self.assertEqual(player.total_moves, 1)
    
    def test_backtrack_detection(self):
        player = Player((0, 0), initial_energy=100)
        player.move((1, 0), cost=1)
        player.move((-1, 0), cost=1)
        self.assertEqual(player.backtrack_count, 1)
    
    def test_state_features(self):
        player = Player((0, 0), initial_energy=100)
        for _ in range(5):
            player.move((1, 0), cost=1)
            player.move((0, 1), cost=1)
        features = player.get_state_features()
        self.assertIn('path_entropy', features)
        self.assertIn('energy_ratio', features)


class TestRulesEngine(unittest.TestCase):
    def test_rule_initialization(self):
        rules = HiddenRules(difficulty='medium')
        self.assertEqual(rules.move_costs['up'], 1)
        self.assertEqual(rules.difficulty, 'medium')
    
    def test_move_cost_calculation(self):
        rules = HiddenRules()
        cost = rules.get_move_cost((1, 0), {})
        self.assertEqual(cost, 1)
    
    def test_rule_parameters_application(self):
        rules = HiddenRules()
        rules.apply_rl_parameters({
            'move_costs': {'right': 3},
            'repetitive_penalty': 2
        })
        self.assertEqual(rules.move_costs['right'], 3)
        self.assertEqual(rules.repetitive_move_penalty, 2)
    
    def test_difficulty_presets(self):
        easy_rules = HiddenRules(difficulty='easy')
        hard_rules = HiddenRules(difficulty='hard')
        self.assertLess(easy_rules.move_failure_probability, hard_rules.move_failure_probability)
    
    def test_difficulty_adjustment(self):
        rules = HiddenRules()
        initial_penalty = rules.repetitive_move_penalty
        rules.adjust_difficulty(0.9)
        self.assertGreater(rules.repetitive_move_penalty, initial_penalty)


class TestHintSystem(unittest.TestCase):
    def test_bfs_pathfinding(self):
        found, next_move, path, distance = bfs_pathfind((0, 0), (2, 2), 10)
        self.assertTrue(found)
        self.assertIsNotNone(next_move)
        self.assertGreater(distance, 0)
    
    def test_exit_reachability(self):
        reachable, distance = check_exit_reachable((0, 0))
        if reachable:
            self.assertGreater(distance, 0)


class TestRLAgent(unittest.TestCase):
    def test_agent_initialization(self):
        agent = DQNAgent(state_dim=18, action_dim=10)
        self.assertEqual(agent.state_dim, 18)
        self.assertEqual(agent.action_dim, 10)
    
    def test_action_selection(self):
        agent = DQNAgent(state_dim=18, action_dim=10)
        import numpy as np
        state = np.random.rand(18)
        action = agent.get_action(state, mode='eval')
        self.assertGreaterEqual(action, 0)
        self.assertLess(action, 10)
    
    def test_memory_storage(self):
        agent = DQNAgent()
        import numpy as np
        state = np.random.rand(18)
        agent.remember(state, 0, 10.0, state, False)
        self.assertEqual(len(agent.memory), 1)


class TestGameState(unittest.TestCase):
    def test_state_vector_generation(self):
        player = Player((0, 0), initial_energy=100)
        rules = HiddenRules()
        game_state = GameState(player, rules, grid_size=10)
        state_vector = game_state.get_state_vector()
        self.assertEqual(len(state_vector), 18)
    
    def test_state_dimension(self):
        player = Player((0, 0), initial_energy=100)
        rules = HiddenRules()
        game_state = GameState(player, rules)
        dim = game_state.get_state_dimension()
        self.assertEqual(dim, 18)


def run_tests():
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    suite.addTests(loader.loadTestsFromTestCase(TestMazeGeneration))
    suite.addTests(loader.loadTestsFromTestCase(TestPlayerSystem))
    suite.addTests(loader.loadTestsFromTestCase(TestRulesEngine))
    suite.addTests(loader.loadTestsFromTestCase(TestHintSystem))
    suite.addTests(loader.loadTestsFromTestCase(TestRLAgent))
    suite.addTests(loader.loadTestsFromTestCase(TestGameState))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("="*60)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
