import random
from collections import deque

import utils.transport
import utils.session
class Maze:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [[1 for _ in range(width)] for _ in range(height)]
        self.start = (0, 0)
        self.end = (height - 1, width - 1)
        
    def generate(self):
        """Generate maze using recursive backtracking"""
        stack = [(0, 0)]
        self.grid[0][0] = 0
        
        while stack:
            y, x = stack[-1]
            neighbors = []
            
            for dy, dx in [(0, 2), (2, 0), (0, -2), (-2, 0)]:
                ny, nx = y + dy, x + dx
                if 0 <= ny < self.height and 0 <= nx < self.width and self.grid[ny][nx] == 1:
                    neighbors.append((ny, nx, y + dy//2, x + dx//2))
            
            if neighbors:
                ny, nx, wy, wx = random.choice(neighbors)
                self.grid[ny][nx] = 0
                self.grid[wy][wx] = 0
                stack.append((ny, nx))
            else:
                stack.pop()
    
    def solve(self):
        """Solve maze using BFS to find shortest path"""
        queue = deque([(self.start, [self.start])])
        visited = {self.start}
        
        while queue:
            (y, x), path = queue.popleft()
            
            if (y, x) == self.end:
                return path
            
            for dy, dx in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                ny, nx = y + dy, x + dx
                if (0 <= ny < self.height and 0 <= nx < self.width and 
                    self.grid[ny][nx] == 0 and (ny, nx) not in visited):
                    visited.add((ny, nx))
                    queue.append(((ny, nx), path + [(ny, nx)]))
        
        return []
    
    def display(self, path=None):
        """Display maze with optional solution path"""
        path_set = set(path) if path else set()
        
        for y in range(self.height):
            row = ""
            for x in range(self.width):
                if (y, x) == self.start:
                    row += "S"
                elif (y, x) == self.end:
                    row += "E"
                elif (y, x) in path_set:
                    row += "*"
                elif self.grid[y][x] == 1:
                    row += "█"
                else:
                    row += " "
            print(row)

def main():
    print("=== Maze Solver & Generator ===\n")
    
    try:
        width = int(input("Enter maze width (odd number, min 5): ") or "11")
        height = int(input("Enter maze height (odd number, min 5): ") or "11")
        
        # Ensure odd dimensions
        width = width if width % 2 == 1 else width + 1
        height = height if height % 2 == 1 else height + 1
        
        print(f"\nGenerating {width}x{height} maze...\n")
        
        maze = Maze(width, height)
        maze.generate()
        
        print("Generated Maze:")
        maze.display()
        
        print("\nSolving maze...\n")
        path = maze.solve()
        
        if path:
            print(f"Solution found! Path length: {len(path)}\n")
            print("Maze with Solution:")
            maze.display(path)
        else:
            print("No solution found!")
            
    except ValueError:
        print("Invalid input. Please enter numbers.")
    except KeyboardInterrupt:
        print("\n\nExiting...")

if __name__ == '__main__':
    main()
