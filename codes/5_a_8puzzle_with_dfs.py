# 8-Puzzle Problem - Depth First Search

def print_board(board):
    """Print the puzzle board"""
    for row in board:
        for val in row:
            if val == 0:
                print("  ", end=" ")
            else:
                print(f"{val} ", end=" ")
        print()

def get_blank_position(board):
    """Find position of blank (0)"""
    for i in range(3):
        for j in range(3):
            if board[i][j] == 0:
                return i, j

def get_successors(board):
    """Generate all possible successor states"""
    successors = []
    blank_row, blank_col = get_blank_position(board)
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right
    
    for dr, dc in moves:
        new_row, new_col = blank_row + dr, blank_col + dc
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            # Create new board with swapped positions
            new_board = [row[:] for row in board]
            new_board[blank_row][blank_col], new_board[new_row][new_col] = \
                new_board[new_row][new_col], new_board[blank_row][blank_col]
            successors.append(new_board)
    
    return successors

def board_to_tuple(board):
    """Convert board to tuple for hashing"""
    return tuple(tuple(row) for row in board)

def puzzle_dfs(initial, goal, max_depth=25):
    print("8-Puzzle Problem - Depth First Search")
    print("Initial State:")
    print_board(initial)
    print("\nGoal State:")
    print_board(goal)
    
    goal_tuple = board_to_tuple(goal)
    stack = [(initial, [initial], 0)]  # (board, path, depth)
    visited = set()
    
    while stack:
        board, path, depth = stack.pop()
        
        if depth > max_depth:
            continue
        
        board_tuple = board_to_tuple(board)
        
        if board_tuple == goal_tuple:
            print(f"\nSolution found using DFS!")
            print(f"Number of moves: {len(path) - 1}")
            print("\nSolution path:")
            for i, step in enumerate(path):
                print(f"\nStep {i}:")
                print_board(step)
            return True
        
        if board_tuple in visited:
            continue
        visited.add(board_tuple)
        
        for successor in get_successors(board):
            if board_to_tuple(successor) not in visited:
                stack.append((successor, path + [successor], depth + 1))
    
    print("No solution found (may need higher depth limit)!")
    return False

if __name__ == "__main__":
    initial = [[1, 2, 3], [4, 0, 6], [7, 5, 8]]
    goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
    puzzle_dfs(initial, goal, 25)
