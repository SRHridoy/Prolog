# Maze Problem - Iterative Deepening Search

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

def maze_idds(max_depth=20):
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
    
    def dls_helper(row, col, path, limit, visited):
        if (row, col) == goal:
            return path
        
        if limit <= 0:
            return None
        
        if (row, col) in visited:
            return None
        visited.add((row, col))
        
        # Generate possible moves (up, down, left, right)
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_row, new_col = row + dr, col + dc
            if (0 <= new_row < len(maze) and 0 <= new_col < len(maze[0]) and
                maze[new_row][new_col] == 0 and (new_row, new_col) not in visited):
                result = dls_helper(new_row, new_col, path + [(new_row, new_col)], limit - 1, visited)
                if result:
                    return result
        
        visited.remove((row, col))
        return None
    
    print("Maze Problem - Iterative Deepening Search")
    print(f"Start: {start}")
    print(f"Goal: {goal}")
    print(f"Max Depth: {max_depth}")
    print("\nInitial Maze (S=Start, G=Goal, #=Wall):")
    print_maze_with_path(maze, [start, goal])
    
    for depth in range(max_depth + 1):
        print(f"\nTrying depth: {depth}")
        visited = set()
        result = dls_helper(start[0], start[1], [start], depth, visited)
        
        if result:
            print("\nSolution found using Iterative Deepening Search!")
            print(f"Number of steps: {len(result) - 1}")
            print("\nPath (Row, Col):")
            for step in result:
                print(f"  {step}")
            print("\nMaze with path:")
            print_maze_with_path(maze, result)
            return True
    
    print("\nNo solution found within max depth!")
    return False

if __name__ == "__main__":
    maze_idds(15)
