# Farmer, Goat, Cabbage, and Tiger Problem - Iterative Deepening Search

def is_valid(farmer, goat, cabbage, tiger):
    """Check if state is valid"""
    # Goat eats cabbage if farmer not present
    if goat == cabbage and farmer != goat:
        return False
    # Tiger eats goat if farmer not present
    if tiger == goat and farmer != tiger:
        return False
    return True

def farmer_problem_idds(max_depth=15):
    
    def dls_helper(farmer, goat, cabbage, tiger, path, limit, visited):
        # Goal: All on right side
        if farmer == 1 and goat == 1 and cabbage == 1 and tiger == 1:
            return path
        
        if limit <= 0:
            return None
        
        state = (farmer, goat, cabbage, tiger)
        if state in visited:
            return None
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
                result = dls_helper(*new_state, path + [new_state], limit - 1, visited)
                if result:
                    return result
        
        visited.remove(state)
        return None
    
    print("Farmer, Goat, Cabbage, and Tiger Problem - Iterative Deepening Search")
    print("Initial: All on left side")
    print("Goal: All on right side")
    print("Constraints: Goat can't be left alone with cabbage or tiger")
    print(f"Max Depth: {max_depth}\n")
    
    for depth in range(max_depth + 1):
        print(f"Trying depth: {depth}")
        visited = set()
        result = dls_helper(0, 0, 0, 0, [(0, 0, 0, 0)], depth, visited)
        
        if result:
            print("\nSolution found using Iterative Deepening Search!")
            print(f"Number of steps: {len(result) - 1}")
            print("\nPath (Farmer, Goat, Cabbage, Tiger) [0=Left, 1=Right]:")
            for step in result:
                print(f"  {step}")
            return True
    
    print("No solution found within max depth!")
    return False

if __name__ == "__main__":
    farmer_problem_idds(10)
