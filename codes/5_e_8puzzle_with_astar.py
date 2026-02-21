# 8-Puzzle Problem - A* Search
import heapq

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

def manhattan_distance(board, goal):
    """Calculate Manhattan distance heuristic"""
    distance = 0
    for i in range(3):
        for j in range(3):
            val = board[i][j]
            if val != 0:
                # Find goal position of this value
                for gi in range(3):
                    for gj in range(3):
                        if goal[gi][gj] == val:
                            distance += abs(i - gi) + abs(j - gj)
    return distance

def puzzle_astar(initial, goal):
    print("8-Puzzle Problem - A* Search (Manhattan Distance Heuristic)")
    print("Initial State:")
    print_board(initial)
    print("\nGoal State:")
    print_board(goal)
    
    goal_tuple = board_to_tuple(goal)
    # Priority queue: (f_score, g_score, board, path)
    heap = [(manhattan_distance(initial, goal), 0, initial, [initial])]
    visited = set()
    visited.add(board_to_tuple(initial))
    nodes_explored = 0
    
    while heap:
        f_score, g_score, board, path = heapq.heappop(heap)
        nodes_explored += 1
        board_tuple = board_to_tuple(board)
        
        if board_tuple == goal_tuple:
            print(f"\nSolution found using A* Search!")
            print(f"Number of moves: {len(path) - 1}")
            print(f"Nodes explored: {nodes_explored}")
            print("\nSolution path:")
            for i, step in enumerate(path):
                print(f"\nStep {i}:")
                print_board(step)
            return True
        
        for successor in get_successors(board):
            successor_tuple = board_to_tuple(successor)
            if successor_tuple not in visited:
                visited.add(successor_tuple)
                new_g = g_score + 1
                new_h = manhattan_distance(successor, goal)
                new_f = new_g + new_h
                heapq.heappush(heap, (new_f, new_g, successor, path + [successor]))
    
    print("No solution found!")
    return False

if __name__ == "__main__":
    initial = [[1, 2, 3], [4, 0, 6], [7, 5, 8]]
    goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
    puzzle_astar(initial, goal)
