# 8-Puzzle Problem - Iterative Deepening Search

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

def puzzle_idds(initial, goal, max_depth=15):
    
    def dls_helper(board, path, limit, visited, goal_tuple):
        board_tuple = board_to_tuple(board)
        
        if board_tuple == goal_tuple:
            return path
        
        if limit <= 0:
            return None
        
        if board_tuple in visited:
            return None
        visited.add(board_tuple)
        
        for successor in get_successors(board):
            successor_tuple = board_to_tuple(successor)
            if successor_tuple not in visited:
                result = dls_helper(successor, path + [successor], limit - 1, visited, goal_tuple)
                if result:
                    return result
        
        visited.remove(board_tuple)
        return None
    
    print("8-Puzzle Problem - Iterative Deepening Search")
    print("Initial State:")
    print_board(initial)
    print("\nGoal State:")
    print_board(goal)
    print(f"Max Depth: {max_depth}")
    
    goal_tuple = board_to_tuple(goal)
    
    for depth in range(max_depth + 1):
        print(f"\nTrying depth: {depth}")
        visited = set()
        result = dls_helper(initial, [initial], depth, visited, goal_tuple)
        
        if result:
            print(f"\nSolution found using Iterative Deepening Search!")
            print(f"Number of moves: {len(result) - 1}")
            print("\nSolution path:")
            for i, step in enumerate(result):
                print(f"\nStep {i}:")
                print_board(step)
            return True
    
    print("\nNo solution found within max depth!")
    return False

if __name__ == "__main__":
    initial = [[1, 2, 3], [4, 0, 6], [7, 5, 8]]
    goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
    puzzle_idds(initial, goal, 15)
