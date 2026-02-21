# Missionaries and Cannibals Problem - Iterative Deepening Search

def is_valid(m, c):
    """Check if state is valid"""
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False
    if m > 0 and m < c:  # Cannibals outnumber missionaries
        return False
    return True

def missionaries_cannibals_idds(max_depth=20):
    
    def dls_helper(ml, cl, mr, cr, boat_left, path, limit, visited):
        # Goal: All on right side
        if ml == 0 and cl == 0 and not boat_left:
            return path
        
        if limit <= 0:
            return None
        
        state = (ml, cl, mr, cr, boat_left)
        if state in visited:
            return None
        visited.add(state)
        
        # Generate possible moves: (missionaries, cannibals)
        moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]
        
        for m, c in moves:
            if boat_left:  # Move from left to right
                new_ml, new_cl = ml - m, cl - c
                new_mr, new_cr = mr + m, cr + c
                new_boat = False
            else:  # Move from right to left
                new_ml, new_cl = ml + m, cl + c
                new_mr, new_cr = mr - m, cr - c
                new_boat = True
            
            if is_valid(new_ml, new_cl) and is_valid(new_mr, new_cr):
                new_state = (new_ml, new_cl, new_mr, new_cr, new_boat)
                if new_state not in visited:
                    result = dls_helper(new_ml, new_cl, new_mr, new_cr, new_boat,
                                      path + [new_state], limit - 1, visited)
                    if result:
                        return result
        
        visited.remove(state)
        return None
    
    print("Missionaries and Cannibals Problem - Iterative Deepening Search")
    print("Initial: 3 missionaries, 3 cannibals on left side")
    print("Goal: All on right side")
    print("Boat capacity: 2 people")
    print(f"Max Depth: {max_depth}\n")
    
    for depth in range(max_depth + 1):
        print(f"Trying depth: {depth}")
        visited = set()
        result = dls_helper(3, 3, 0, 0, True, [(3, 3, 0, 0, True)], depth, visited)
        
        if result:
            print("\nSolution found using Iterative Deepening Search!")
            print(f"Number of steps: {len(result) - 1}")
            print("\nPath (M_Left, C_Left, M_Right, C_Right, Boat):")
            for step in result:
                boat = "Left" if step[4] else "Right"
                print(f"  ({step[0]}, {step[1]}, {step[2]}, {step[3]}, {boat})")
            return True
    
    print("No solution found within max depth!")
    return False

if __name__ == "__main__":
    missionaries_cannibals_idds(15)
