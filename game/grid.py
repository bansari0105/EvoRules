"""
Grid Configuration Module
Provides static and procedurally generated mazes
"""

import random
from collections import deque

# Default static grid (for backward compatibility)
STATIC_GRID = [
    ['S', '.', '.', '.', '#', '.', '.', '.', '.', '.'],
    ['.', '#', '#', '.', '#', '.', '#', '#', '.', '.'],
    ['.', '.', '.', '.', '.', '.', '.', '#', '.', '.'],
    ['#', '.', '#', '#', '#', '.', '.', '#', '.', '.'],
    ['.', '.', '.', '.', '#', '.', '.', '.', '.', '.'],
    ['.', '#', '.', '.', '#', '#', '#', '.', '#', '.'],
    ['.', '#', '.', '.', '.', '.', '.', '.', '#', '.'],
    ['.', '#', '#', '#', '#', '.', '#', '.', '.', '.'],
    ['.', '.', '.', '.', '.', '.', '.', '#', '#', '.'],
    ['.', '.', '#', '.', '#', '.', '.', '.', '.', 'E']
]

GRID = STATIC_GRID
GRID_SIZE = 10
START = (0, 0)  # Row, Col
EXIT = (9, 9)   # Row, Col


class MazeGenerator:
    """Procedurally generates solvable mazes using DFS algorithm"""
    
    def __init__(self, size=10, difficulty='medium', seed=None):
        """
        Initialize maze generator
        size: grid size (default 10x10)
        difficulty: 'easy', 'medium', 'hard'
        seed: for reproducible mazes
        """
        self.size = size
        self.difficulty = difficulty
        self.seed = seed
        if seed:
            random.seed(seed)
        
        # Difficulty parameters (wall density)
        self.wall_density = {
            'easy': 0.15,
            'medium': 0.25,
            'hard': 0.40
        }
    
    def generate(self):
        """Generate a solvable maze using DFS"""
        # Create empty grid
        grid = [['.' for _ in range(self.size)] for _ in range(self.size)]
        
        # Mark start and exit as non-wall
        grid[0][0] = 'S'
        grid[self.size-1][self.size-1] = 'E'
        
        # Add walls using random walk DFS
        density = self.wall_density[self.difficulty]
        wall_count = int((self.size * self.size) * density)
        
        walls_added = 0
        while walls_added < wall_count:
            row = random.randint(0, self.size - 1)
            col = random.randint(0, self.size - 1)
            
            # Don't wall off start or exit
            if (row, col) == (0, 0) or (row, col) == (self.size-1, self.size-1):
                continue
            
            # Keep some margin around start and exit
            if (row <= 1 and col <= 1) or (row >= self.size-2 and col >= self.size-2):
                if random.random() > 0.3:  # 70% chance to skip
                    continue
            
            if grid[row][col] != '#':
                grid[row][col] = '#'
                walls_added += 1
        
        # Ensure path exists from start to exit
        if not self._is_solvable(grid):
            grid = self.generate()  # Regenerate if not solvable
        
        return grid
    
    def _is_solvable(self, grid):
        """Check if maze is solvable using BFS"""
        queue = deque([(0, 0)])
        visited = {(0, 0)}
        
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        while queue:
            row, col = queue.popleft()
            
            if (row, col) == (self.size-1, self.size-1):
                return True
            
            for dr, dc in directions:
                new_row, new_col = row + dr, col + dc
                
                if (0 <= new_row < self.size and 
                    0 <= new_col < self.size and
                    (new_row, new_col) not in visited and
                    grid[new_row][new_col] != '#'):
                    
                    visited.add((new_row, new_col))
                    queue.append((new_row, new_col))
        
        return False


def is_valid_position(row, col, grid_size=None):
    """Check if position is within grid bounds"""
    if grid_size is None:
        grid_size = GRID_SIZE
    return 0 <= row < grid_size and 0 <= col < grid_size


def is_wall(row, col, grid=None):
    """Check if position is a wall"""
    if grid is None:
        grid = GRID
    if not is_valid_position(row, col, len(grid)):
        return True
    return grid[row][col] == '#'


def get_cell(row, col, grid=None):
    """Get cell value at position"""
    if grid is None:
        grid = GRID
    if not is_valid_position(row, col, len(grid)):
        return None
    return grid[row][col]


def display_grid(player_pos, grid=None, ai_pos=None):
    """
    Display the grid with player position marked
    ai_pos: optional AI position to display
    """
    if grid is None:
        grid = GRID
    
    size = len(grid)
    print("\n" + "="*max(40, size*2+2))
    for row in range(size):
        line = ""
        for col in range(size):
            cell = grid[row][col]
            if (row, col) == player_pos:
                line += "P "  # Player
            elif ai_pos and (row, col) == ai_pos:
                line += "🤖 "  # AI
            elif cell == 'S':
                line += "S "  # Start
            elif cell == 'E':
                line += "E "  # Exit
            elif cell == '#':
                line += "█ "  # Wall
            else:
                line += ". "  # Empty
        print(line)
    print("="*max(40, size*2+2))


def generate_maze(size=10, difficulty='medium', seed=None):
    """
    Generate a new procedural maze
    
    Args:
        size: Grid size (e.g., 10 for 10x10)
        difficulty: 'easy', 'medium', or 'hard'
        seed: Random seed for reproducibility
    
    Returns:
        tuple: (grid, start_pos, exit_pos)
    """
    generator = MazeGenerator(size, difficulty, seed)
    grid = generator.generate()
    return grid, (0, 0), (size-1, size-1)