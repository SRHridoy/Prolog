# Water Jug Problem - Depth Limited Search

def water_jug_dls(capacity1, capacity2, target, depth_limit):
    
    def dls_helper(jug1, jug2, path, limit, visited):
        if jug1 == target or jug2 == target:
            print("Solution found using Depth-Limited Search!")
            print(f"Number of steps: {len(path) - 1}")
            print("\nPath (Jug1, Jug2):")
            for step in path:
                print(f"  {step}")
            return True
        
        if limit <= 0:
            return False
        
        state = (jug1, jug2)
        if state in visited:
            return False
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
                if dls_helper(next_state[0], next_state[1], path + [next_state], limit - 1, visited):
                    return True
        
        visited.remove(state)
        return False
    
    visited = set()
    if not dls_helper(0, 0, [(0, 0)], depth_limit, visited):
        print("No solution found within depth limit!")
        return False
    return True

if __name__ == "__main__":
    print("Water Jug Problem - Depth Limited Search")
    print("Jug 1 capacity: 4L")
    print("Jug 2 capacity: 3L")
    print("Target: 2L")
    print("Depth Limit: 10\n")
    water_jug_dls(4, 3, 2, 10)
