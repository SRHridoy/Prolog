# Water Jug Problem - Iterative Deepening Search

def water_jug_idds(capacity1, capacity2, target, max_depth=20):
    
    def dls_helper(jug1, jug2, path, limit, visited):
        if jug1 == target or jug2 == target:
            return path
        
        if limit <= 0:
            return None
        
        state = (jug1, jug2)
        if state in visited:
            return None
        visited.add(state)
        
        # Generate all possible next states
        moves = [
            (capacity1, jug2),  # Fill jug1
            (jug1, capacity2),  # Fill jug2
            (0, jug2),  # Empty jug1
            (jug1, 0),  # Empty jug2
            (jug1 - min(jug1, capacity2 - jug2), jug2 + min(jug1, capacity2 - jug2)),  # Pour jug1 to jug2
            (jug1 + min(jug2, capacity1 - jug1), jug2 - min(jug2, capacity1 - jug1))   # Pour jug2 to jug1
        ]
        
        for next_state in moves:
            if next_state not in visited:
                result = dls_helper(next_state[0], next_state[1], path + [next_state], limit - 1, visited)
                if result:
                    return result
        
        visited.remove(state)
        return None
    
    print("Water Jug Problem - Iterative Deepening Search")
    print("Jug 1 capacity: 4L")
    print("Jug 2 capacity: 3L")
    print("Target: 2L")
    print(f"Max Depth: {max_depth}\n")
    
    for depth in range(max_depth + 1):
        print(f"Trying depth: {depth}")
        visited = set()
        result = dls_helper(0, 0, [(0, 0)], depth, visited)
        if result:
            print("\nSolution found using Iterative Deepening Search!")
            print(f"Number of steps: {len(result) - 1}")
            print("\nPath (Jug1, Jug2):")
            for step in result:
                print(f"  {step}")
            return True
    
    print("No solution found within max depth!")
    return False

if __name__ == "__main__":
    water_jug_idds(4, 3, 2, 15)
