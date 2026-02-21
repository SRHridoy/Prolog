# Maze Problem - Breadth First Search
from collections import deque

def print_maze_with_path(maze, path):
    """Print maze with solution path"""
    path_set = set(path)
    for i in range(len(maze)):
        for j in range(len(maze[0])):
            if (i, j) == path[0]:
                print("S ", end="")
            elif (i, j) == path[-1]:
                print("G ", end="")
            elif maze[i][j] == 1:
                print("# ", end="")
            elif (i, j) in path_set:
                print(". ", end="")
            else:
                print("  ", end="")
        print()

def maze_bfs():
    # Maze: 0 = path, 1 = wall
    maze = [
        [0, 1, 0, 0, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 0, 1, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 0, 1, 0]
    ]
    start = (0, 0)
    goal = (4, 4)
    
    print("Maze Problem - Breadth First Search")
    print(f"Start: {start}")
    print(f"Goal: {goal}")
    print("\nInitial Maze (S=Start, G=Goal, #=Wall):")
    print_maze_with_path(maze, [start, goal])
    
    queue = deque([(start[0], start[1], [start])])  # (row, col, path)
    visited = set()
    
    while queue:
        row, col, path = queue.popleft()
        
        if (row, col) == goal:
            print("\nSolution found using BFS!")
            print(f"Number of steps: {len(path) - 1}")
            print("\nPath (Row, Col):")
            for step in path:
                print(f"  {step}")
            print("\nMaze with path:")
            print_maze_with_path(maze, path)
            return True
        
        if (row, col) in visited:
            continue
        visited.add((row, col))
        
        # Generate possible moves (up, down, left, right)
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_row, new_col = row + dr, col + dc
            if (0 <= new_row < len(maze) and 0 <= new_col < len(maze[0]) and
                maze[new_row][new_col] == 0 and (new_row, new_col) not in visited):
                queue.append((new_row, new_col, path + [(new_row, new_col)]))
    
    print("No solution found!")
    return False

if __name__ == "__main__":
    maze_bfs()
