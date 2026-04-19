"""
Hint Engine Module
Provides BFS-based pathfinding hints to help players
"""

from collections import deque
from game.grid import is_valid_position, is_wall, EXIT

def bfs_pathfind(start, goal, grid_size=10):
    """
    BFS pathfinding from start to goal
    Returns: (path_found, next_move, full_path, distance)
    """
    if start == goal:
        return (True, None, [start], 0)
    
    queue = deque([(start, [start])])
    visited = {start}
    
    directions = [
        (-1, 0, '↑'),  # up
        (1, 0, '↓'),   # down
        (0, -1, '←'),  # left
        (0, 1, '→')    # right
    ]
    
    while queue:
        current_pos, path = queue.popleft()
        
        for dr, dc, symbol in directions:
            new_row = current_pos[0] + dr
            new_col = current_pos[1] + dc
            new_pos = (new_row, new_col)
            
            # Check if valid move
            if not is_valid_position(new_row, new_col):
                continue
            if is_wall(new_row, new_col):
                continue
            if new_pos in visited:
                continue
            
            new_path = path + [new_pos]
            
            # Check if reached goal
            if new_pos == goal:
                next_move = (new_path[1][0] - start[0], new_path[1][1] - start[1])
                return (True, next_move, new_path, len(new_path) - 1)
            
            visited.add(new_pos)
            queue.append((new_pos, new_path))
    
    # No path found
    return (False, None, [], -1)

def get_hint(player_pos):
    """
    Get a hint for the next move
    Returns: (hint_message, next_direction)
    """
    found, next_move, path, distance = bfs_pathfind(player_pos, EXIT)
    
    if not found:
        return ("❌ No path to exit found from current position!", None)
    
    # Convert move to symbol
    move_symbols = {
        (-1, 0): '↑ (w)',
        (1, 0): '↓ (s)',
        (0, -1): '← (a)',
        (0, 1): '→ (d)'
    }
    
    symbol = move_symbols.get(next_move, '?')
    hint = f"💡 HINT: Try moving {symbol} | Distance to exit: {distance} moves"
    
    return (hint, next_move)

def check_exit_reachable(start):
    """
    Check if exit is reachable from start position
    Returns: (reachable, distance)
    """
    found, _, _, distance = bfs_pathfind(start, EXIT)
    return (found, distance)