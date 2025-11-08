"""
Maze Solver Project
Design and Analysis of Algorithms (DAA) Course

This program implements multiple pathfinding algorithms (BFS, DFS, A*) 
to solve mazes and compares their performance.
"""

import time
import collections
import heapq
from typing import List, Tuple, Optional, Set
from enum import Enum


class CellType(Enum):
    """Enumeration for different cell types in the maze"""
    OPEN = 0      # Open path
    WALL = 1      # Wall/obstacle
    START = 2     # Starting position
    GOAL = 3      # Goal position
    PATH = 4      # Path found by algorithm


class MazeSolver:
    """
    Main class for solving mazes using various pathfinding algorithms.
    
    The maze is represented as a 2D grid where:
    - 0 represents an open path
    - 1 represents a wall
    """
    
    def __init__(self, rows: int, cols: int, maze: List[List[int]] = None):
        """
        Initialize the maze solver.
        
        Args:
            rows: Number of rows in the maze
            cols: Number of columns in the maze
            maze: Optional pre-built maze grid. If None, a default maze is created.
        """
        self.rows = rows
        self.cols = cols
        
        # Initialize maze grid
        if maze is None:
            self.maze = [[0 for _ in range(cols)] for _ in range(rows)]
        else:
            self.maze = maze
        
        # Directions: up, down, left, right (4-connected grid)
        self.directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        # Store algorithm results
        self.results = {}
    
    def is_valid(self, row: int, col: int) -> bool:
        """
        Check if a cell position is valid and traversable.
        
        Args:
            row: Row index
            col: Column index
            
        Returns:
            True if the cell is within bounds and is not a wall
        """
        return (0 <= row < self.rows and 
                0 <= col < self.cols and 
                self.maze[row][col] != 1)
    
    def bfs(self, start: Tuple[int, int], goal: Tuple[int, int]) -> Tuple[Optional[List[Tuple[int, int]]], dict]:
        """
        Breadth-First Search algorithm implementation.
        
        Time Complexity: O(V + E) where V = number of vertices (cells), E = edges (connections)
        Space Complexity: O(V) for the queue and visited set
        
        BFS guarantees finding the shortest path in an unweighted graph.
        
        Args:
            start: Starting position (row, col)
            goal: Goal position (row, col)
            
        Returns:
            Tuple of (path as list of coordinates, performance metrics dictionary)
        """
        start_time = time.time()
        nodes_explored = 0
        max_queue_size = 0
        
        # Queue for BFS: stores (current_position, path_taken)
        queue = collections.deque([(start, [start])])
        visited: Set[Tuple[int, int]] = {start}
        
        while queue:
            max_queue_size = max(max_queue_size, len(queue))
            current, path = queue.popleft()
            nodes_explored += 1
            
            # Check if goal is reached
            if current == goal:
                elapsed_time = time.time() - start_time
                return path, {
                    'time': elapsed_time,
                    'nodes_explored': nodes_explored,
                    'path_length': len(path) - 1,
                    'max_queue_size': max_queue_size,
                    'space_complexity': f'O(V) where V={nodes_explored}'
                }
            
            # Explore neighbors
            for dr, dc in self.directions:
                new_row, new_col = current[0] + dr, current[1] + dc
                neighbor = (new_row, new_col)
                
                if self.is_valid(new_row, new_col) and neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        
        elapsed_time = time.time() - start_time
        return None, {
            'time': elapsed_time,
            'nodes_explored': nodes_explored,
            'path_length': None,
            'max_queue_size': max_queue_size,
            'space_complexity': f'O(V) where V={nodes_explored}'
        }
    
    def dfs(self, start: Tuple[int, int], goal: Tuple[int, int]) -> Tuple[Optional[List[Tuple[int, int]]], dict]:
        """
        Depth-First Search algorithm implementation.
        
        Time Complexity: O(V + E) where V = number of vertices, E = edges
        Space Complexity: O(V) for the recursion stack and visited set
        
        DFS does NOT guarantee finding the shortest path, but may be more memory efficient.
        
        Args:
            start: Starting position (row, col)
            goal: Goal position (row, col)
            
        Returns:
            Tuple of (path as list of coordinates, performance metrics dictionary)
        """
        start_time = time.time()
        nodes_explored = 0
        max_stack_size = 0
        
        # Stack for DFS (can be implemented with recursion or explicit stack)
        stack = [(start, [start])]
        visited: Set[Tuple[int, int]] = {start}
        
        while stack:
            max_stack_size = max(max_stack_size, len(stack))
            current, path = stack.pop()
            nodes_explored += 1
            
            # Check if goal is reached
            if current == goal:
                elapsed_time = time.time() - start_time
                return path, {
                    'time': elapsed_time,
                    'nodes_explored': nodes_explored,
                    'path_length': len(path) - 1,
                    'max_stack_size': max_stack_size,
                    'space_complexity': f'O(V) where V={nodes_explored}'
                }
            
            # Explore neighbors (process in reverse order for consistent behavior)
            for dr, dc in reversed(self.directions):
                new_row, new_col = current[0] + dr, current[1] + dc
                neighbor = (new_row, new_col)
                
                if self.is_valid(new_row, new_col) and neighbor not in visited:
                    visited.add(neighbor)
                    stack.append((neighbor, path + [neighbor]))
        
        elapsed_time = time.time() - start_time
        return None, {
            'time': elapsed_time,
            'nodes_explored': nodes_explored,
            'path_length': None,
            'max_stack_size': max_stack_size,
            'space_complexity': f'O(V) where V={nodes_explored}'
        }
    
    def heuristic(self, pos: Tuple[int, int], goal: Tuple[int, int]) -> int:
        """
        Manhattan distance heuristic for A* algorithm.
        
        This is admissible (never overestimates) and consistent for grid-based mazes.
        
        Args:
            pos: Current position (row, col)
            goal: Goal position (row, col)
            
        Returns:
            Manhattan distance between positions
        """
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])
    
    def astar(self, start: Tuple[int, int], goal: Tuple[int, int]) -> Tuple[Optional[List[Tuple[int, int]]], dict]:
        """
        A* (A-Star) algorithm implementation for optimal pathfinding.
        
        Time Complexity: O(b^d) where b = branching factor, d = depth
        Space Complexity: O(b^d) for the priority queue
        
        A* is optimal and complete when using an admissible heuristic.
        It combines the benefits of Dijkstra's algorithm (optimality) with 
        greedy best-first search (efficiency via heuristic).
        
        Args:
            start: Starting position (row, col)
            goal: Goal position (row, col)
            
        Returns:
            Tuple of (path as list of coordinates, performance metrics dictionary)
        """
        start_time = time.time()
        nodes_explored = 0
        max_queue_size = 0
        
        # Priority queue: (f_score, g_score, current_position, path)
        # f_score = g_score + h_score (estimated total cost)
        # g_score = actual cost from start to current
        # h_score = estimated cost from current to goal (heuristic)
        open_set = [(0, 0, start, [start])]
        visited: Set[Tuple[int, int]] = {start}
        g_scores = {start: 0}
        
        while open_set:
            max_queue_size = max(max_queue_size, len(open_set))
            _, g_score, current, path = heapq.heappop(open_set)
            nodes_explored += 1
            
            # Check if goal is reached
            if current == goal:
                elapsed_time = time.time() - start_time
                return path, {
                    'time': elapsed_time,
                    'nodes_explored': nodes_explored,
                    'path_length': len(path) - 1,
                    'max_queue_size': max_queue_size,
                    'space_complexity': f'O(b^d) where explored={nodes_explored}'
                }
            
            # Explore neighbors
            for dr, dc in self.directions:
                new_row, new_col = current[0] + dr, current[1] + dc
                neighbor = (new_row, new_col)
                
                if self.is_valid(new_row, new_col):
                    # Cost to move to neighbor (1 for unweighted grid)
                    tentative_g = g_score + 1
                    
                    # If this path to neighbor is better, update
                    if neighbor not in g_scores or tentative_g < g_scores[neighbor]:
                        g_scores[neighbor] = tentative_g
                        h_score = self.heuristic(neighbor, goal)
                        f_score = tentative_g + h_score
                        
                        if neighbor not in visited:
                            visited.add(neighbor)
                            heapq.heappush(open_set, (f_score, tentative_g, neighbor, path + [neighbor]))
        
        elapsed_time = time.time() - start_time
        return None, {
            'time': elapsed_time,
            'nodes_explored': nodes_explored,
            'path_length': None,
            'max_queue_size': max_queue_size,
            'space_complexity': f'O(b^d) where explored={nodes_explored}'
        }
    
    def display_maze(self, path: List[Tuple[int, int]] = None, 
                    start: Tuple[int, int] = None, 
                    goal: Tuple[int, int] = None):
        """
        Display the maze in the console with visualization.
        
        Args:
            path: List of coordinates representing the solution path
            start: Starting position (row, col)
            goal: Goal position (row, col)
        """
        # Create a display grid
        display = [[' ' for _ in range(self.cols)] for _ in range(self.rows)]
        
        # Mark walls
        for i in range(self.rows):
            for j in range(self.cols):
                if self.maze[i][j] == 1:
                    display[i][j] = '█'  # Wall character
                else:
                    display[i][j] = '·'  # Open path
        
        # Mark path
        if path:
            for pos in path[1:-1]:  # Exclude start and goal
                if display[pos[0]][pos[1]] != '█':
                    display[pos[0]][pos[1]] = '●'  # Path marker
        
        # Mark start and goal
        if start:
            display[start[0]][start[1]] = 'S'
        if goal:
            display[goal[0]][goal[1]] = 'G'
        
        # Print top border
        print("\n" + "=" * (self.cols * 2 + 3))
        print("MAZE VISUALIZATION")
        print("=" * (self.cols * 2 + 3))
        print("Legend: S=Start, G=Goal, ●=Path, █=Wall, ·=Open")
        print("=" * (self.cols * 2 + 3))
        
        # Print column numbers
        print("   ", end="")
        for j in range(self.cols):
            print(f"{j % 10}", end=" ")
        print()
        
        # Print maze with row numbers
        for i in range(self.rows):
            print(f"{i:2d} ", end="")
            for j in range(self.cols):
                print(display[i][j], end=" ")
            print()
        
        print("=" * (self.cols * 2 + 3))
    
    def compare_algorithms(self, start: Tuple[int, int], goal: Tuple[int, int]):
        """
        Compare all implemented algorithms and display results.
        
        Args:
            start: Starting position (row, col)
            goal: Goal position (row, col)
        """
        print("\n" + "="*60)
        print("COMPARING ALGORITHMS")
        print("="*60)
        
        algorithms = [
            ("BFS (Breadth-First Search)", self.bfs),
            ("DFS (Depth-First Search)", self.dfs),
            ("A* (A-Star Algorithm)", self.astar)
        ]
        
        results_summary = []
        
        for name, algorithm_func in algorithms:
            print(f"\n{'='*60}")
            print(f"Running {name}...")
            print('='*60)
            
            path, metrics = algorithm_func(start, goal)
            
            if path:
                print(f"✓ Path found!")
                print(f"  Path length: {metrics['path_length']} steps")
                print(f"  Nodes explored: {metrics['nodes_explored']}")
                print(f"  Execution time: {metrics['time']*1000:.4f} ms")
                print(f"  Space complexity: {metrics['space_complexity']}")
                
                # Display path coordinates
                print(f"\n  Path coordinates:")
                print(f"  {path}")
                
                # Display visualization
                self.display_maze(path, start, goal)
                
                results_summary.append({
                    'name': name,
                    'success': True,
                    'path_length': metrics['path_length'],
                    'nodes_explored': metrics['nodes_explored'],
                    'time': metrics['time'],
                    'space': metrics['space_complexity']
                })
            else:
                print(f"✗ No path found!")
                print(f"  Nodes explored: {metrics['nodes_explored']}")
                print(f"  Execution time: {metrics['time']*1000:.4f} ms")
                
                results_summary.append({
                    'name': name,
                    'success': False,
                    'path_length': None,
                    'nodes_explored': metrics['nodes_explored'],
                    'time': metrics['time'],
                    'space': metrics['space_complexity']
                })
        
        # Print comparison summary
        print("\n" + "="*60)
        print("PERFORMANCE COMPARISON SUMMARY")
        print("="*60)
        print(f"{'Algorithm':<30} {'Time (ms)':<12} {'Nodes':<10} {'Path Length':<12}")
        print("-"*60)
        
        for result in results_summary:
            if result['success']:
                print(f"{result['name']:<30} {result['time']*1000:<12.4f} "
                      f"{result['nodes_explored']:<10} {result['path_length']:<12}")
            else:
                print(f"{result['name']:<30} {result['time']*1000:<12.4f} "
                      f"{result['nodes_explored']:<10} {'No Path':<12}")
        
        # Find best algorithm
        successful_results = [r for r in results_summary if r['success']]
        if successful_results:
            best_time = min(successful_results, key=lambda x: x['time'])
            best_nodes = min(successful_results, key=lambda x: x['nodes_explored'])
            best_path = min(successful_results, key=lambda x: x['path_length'])
            
            print("\n" + "-"*60)
            print("BEST PERFORMANCE:")
            print(f"  Fastest: {best_time['name']} ({best_time['time']*1000:.4f} ms)")
            print(f"  Most Efficient (fewest nodes): {best_nodes['name']} ({best_nodes['nodes_explored']} nodes)")
            print(f"  Shortest Path: {best_path['name']} ({best_path['path_length']} steps)")
        
        print("="*60)


def create_sample_maze(size: int) -> List[List[int]]:
    """
    Create a sample maze for testing.
    
    Args:
        size: Size of the maze (rows and columns)
        
    Returns:
        A 2D list representing the maze
    """
    maze = [[0 for _ in range(size)] for _ in range(size)]
    
    # Add some walls to create a maze pattern
    if size >= 5:
        # Add boundary walls (optional)
        for i in range(size):
            if i % 3 == 0 and i > 0 and i < size - 1:
                for j in range(size):
                    if j != size // 2:
                        maze[i][j] = 1
        
        # Add vertical walls
        for j in range(size):
            if j % 3 == 0 and j > 0 and j < size - 1:
                for i in range(size):
                    if i != size // 2:
                        maze[i][j] = 1
    
    return maze


def main():
    """
    Main function to run the maze solver program.
    """
    print("="*60)
    print("MAZE SOLVER - Design and Analysis of Algorithms")
    print("="*60)
    print("\nThis program solves mazes using BFS, DFS, and A* algorithms.")
    print("Maze representation: 0 = Open path, 1 = Wall\n")
    
    # Get user input
    try:
        rows = int(input("Enter number of rows: "))
        cols = int(input("Enter number of columns: "))
        
        print("\nChoose maze generation:")
        print("1. Empty maze (all open paths)")
        print("2. Sample maze with walls")
        choice = input("Enter choice (1 or 2): ").strip()
        
        if choice == "2":
            maze = create_sample_maze(min(rows, cols))
            # Adjust size if needed
            if len(maze) != rows or len(maze[0]) != cols:
                maze = [[0 for _ in range(cols)] for _ in range(rows)]
                # Add some pattern
                for i in range(rows):
                    for j in range(cols):
                        if (i % 3 == 0 and i > 0 and i < rows - 1 and j != cols // 2) or \
                           (j % 3 == 0 and j > 0 and j < cols - 1 and i != rows // 2):
                            maze[i][j] = 1
        else:
            maze = [[0 for _ in range(cols)] for _ in range(rows)]
        
        # Allow user to add custom walls
        print("\nDo you want to add custom walls? (y/n): ", end="")
        if input().strip().lower() == 'y':
            print("Enter wall positions (row col), or 'done' to finish:")
            while True:
                wall_input = input().strip()
                if wall_input.lower() == 'done':
                    break
                try:
                    r, c = map(int, wall_input.split())
                    if 0 <= r < rows and 0 <= c < cols:
                        maze[r][c] = 1
                        print(f"Wall added at ({r}, {c})")
                    else:
                        print("Invalid position!")
                except:
                    print("Invalid input! Use format: row col")
        
        # Create solver
        solver = MazeSolver(rows, cols, maze)
        
        # Get start and goal positions
        print("\nEnter start position:")
        start_row = int(input("  Row: "))
        start_col = int(input("  Column: "))
        start = (start_row, start_col)
        
        print("\nEnter goal position:")
        goal_row = int(input("  Row: "))
        goal_col = int(input("  Column: "))
        goal = (goal_row, goal_col)
        
        # Validate positions
        if not solver.is_valid(start[0], start[1]) or solver.maze[start[0]][start[1]] == 1:
            print("ERROR: Start position is invalid or on a wall!")
            return
        
        if not solver.is_valid(goal[0], goal[1]) or solver.maze[goal[0]][goal[1]] == 1:
            print("ERROR: Goal position is invalid or on a wall!")
            return
        
        # Display initial maze
        print("\n" + "="*60)
        print("INITIAL MAZE")
        print("="*60)
        solver.display_maze(start=start, goal=goal)
        
        # Run comparison
        solver.compare_algorithms(start, goal)
        
    except ValueError:
        print("ERROR: Invalid input! Please enter valid integers.")
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
    except Exception as e:
        print(f"\nERROR: {e}")


if __name__ == "__main__":
    main()

