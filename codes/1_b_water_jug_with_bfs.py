# Water Jug Problem - Breadth First Search
from collections import deque

def water_jug_bfs(capacity1, capacity2, target):
    visited = set()
    queue = deque([(0, 0, [(0, 0)])])  # (jug1, jug2, path)
    
    while queue:
        jug1, jug2, path = queue.popleft()
        
        if jug1 == target or jug2 == target:
            print("Solution found using BFS!")
            print(f"Number of steps: {len(path) - 1}")
            print("\nPath (Jug1, Jug2):")
            for step in path:
                print(f"  {step}")
            return True
        
        if (jug1, jug2) in visited:
            continue
        visited.add((jug1, jug2))
        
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
                queue.append((next_state[0], next_state[1], path + [next_state]))
    
    print("No solution found!")
    return False

if __name__ == "__main__":
    print("Water Jug Problem - Breadth First Search")
    print("Jug 1 capacity: 4L")
    print("Jug 2 capacity: 3L")
    print("Target: 2L\n")
    water_jug_bfs(4, 3, 2)
