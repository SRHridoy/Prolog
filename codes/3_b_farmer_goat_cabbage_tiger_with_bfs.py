# Farmer, Goat, Cabbage, and Tiger Problem - Breadth First Search
from collections import deque

def is_valid(farmer, goat, cabbage, tiger):
    """Check if state is valid"""
    # Goat eats cabbage if farmer not present
    if goat == cabbage and farmer != goat:
        return False
    # Tiger eats goat if farmer not present
    if tiger == goat and farmer != tiger:
        return False
    return True

def farmer_problem_bfs():
    # State: (farmer, goat, cabbage, tiger) - 0 = left, 1 = right
    queue = deque([(0, 0, 0, 0, [(0, 0, 0, 0)])])  # (f, g, c, t, path)
    visited = set()
    
    while queue:
        farmer, goat, cabbage, tiger, path = queue.popleft()
        
        # Goal: All on right side
        if farmer == 1 and goat == 1 and cabbage == 1 and tiger == 1:
            print("Solution found using BFS!")
            print(f"Number of steps: {len(path) - 1}")
            print("\nPath (Farmer, Goat, Cabbage, Tiger) [0=Left, 1=Right]:")
            for step in path:
                print(f"  {step}")
            return True
        
        state = (farmer, goat, cabbage, tiger)
        if state in visited:
            continue
        visited.add(state)
        
        # Generate possible moves
        new_farmer = 1 - farmer
        moves = []
        
        # Farmer goes alone
        moves.append((new_farmer, goat, cabbage, tiger))
        
        # Farmer takes goat
        if goat == farmer:
            moves.append((new_farmer, new_farmer, cabbage, tiger))
        
        # Farmer takes cabbage
        if cabbage == farmer:
            moves.append((new_farmer, goat, new_farmer, tiger))
        
        # Farmer takes tiger
        if tiger == farmer:
            moves.append((new_farmer, goat, cabbage, new_farmer))
        
        for new_state in moves:
            if is_valid(*new_state) and new_state not in visited:
                queue.append((*new_state, path + [new_state]))
    
    print("No solution found!")
    return False

if __name__ == "__main__":
    print("Farmer, Goat, Cabbage, and Tiger Problem - Breadth First Search")
    print("Initial: All on left side")
    print("Goal: All on right side")
    print("Constraints: Goat can't be left alone with cabbage or tiger\n")
    farmer_problem_bfs()
