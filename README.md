# Maze Solver Project

A comprehensive maze solving application implementing BFS, DFS, and A* algorithms for the Design and Analysis of Algorithms (DAA) course.

## Features

- ✅ **Multiple Algorithms**: Implements BFS, DFS, and A* pathfinding algorithms
- ✅ **Web-Based Frontend**: Beautiful interactive web interface with real-time visualization
- ✅ **Interactive Input**: User-defined maze size, start, and goal positions
- ✅ **Visual Maze Editor**: Click cells to toggle walls, set start/goal positions
- ✅ **Real-Time Visualization**: See algorithms solve mazes with path highlighting
- ✅ **Performance Comparison**: Detailed analysis of time complexity, space complexity, and execution metrics
- ✅ **Console Visualization**: Beautiful text-based maze visualization with path display (CLI mode)
- ✅ **RESTful API**: Flask backend API for frontend integration
- ✅ **Educational Comments**: Comprehensive code documentation for learning purposes
- ✅ **Comprehensive Report**: Detailed project report with algorithm analysis

## Requirements

### For Web Frontend
- Python 3.6 or higher
- Flask and flask-cors (install via `pip install -r requirements.txt`)

### For CLI Only
- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Installation

### Option 1: Web Frontend (Recommended)

1. Clone or download this repository
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the Flask backend:
   ```bash
   python app.py
   ```
4. Open `frontend/index.html` in your web browser
   - Or use a local server: `cd frontend && python -m http.server 8000`
5. See `FRONTEND_SETUP.md` for detailed instructions

### Option 2: Command Line Interface

1. Clone or download this repository
2. Ensure Python 3.6+ is installed
3. Run the Python script:
   ```bash
   python maze_solver.py
   ```

## Usage

### Web Interface (Recommended)

1. Start the Flask server: `python app.py`
2. Open `frontend/index.html` in your browser
3. Use the interactive interface to:
   - Set maze dimensions
   - Generate or manually create mazes
   - Set start and goal positions
   - Run algorithms and compare results
   - View real-time path visualization

### Command Line Interface

Run the program:
```bash
python maze_solver.py
```

Follow the interactive prompts:
1. Enter maze dimensions (rows and columns)
2. Choose maze generation method:
   - Empty maze (all open paths)
   - Sample maze with walls
3. Optionally add custom walls
4. Enter start position (row, column)
5. Enter goal position (row, column)
6. View results and algorithm comparisons

## Example Output

The program will:
- Display the initial maze with visualization
- Run BFS, DFS, and A* algorithms
- Show path visualization for each algorithm
- Display performance comparison table
- Highlight best performing algorithms

## Maze Representation

- `0` = Open path (traversable)
- `1` = Wall (obstacle)
- `S` = Start position
- `G` = Goal position
- `●` = Solution path

## Algorithms Implemented

### 1. Breadth-First Search (BFS)
- **Time Complexity**: O(V + E)
- **Space Complexity**: O(V)
- **Optimality**: ✓ Guarantees shortest path
- **Best For**: Unweighted graphs, shortest path needed

### 2. Depth-First Search (DFS)
- **Time Complexity**: O(V + E)
- **Space Complexity**: O(V)
- **Optimality**: ✗ Not guaranteed shortest
- **Best For**: Memory-constrained environments

### 3. A* (A-Star)
- **Time Complexity**: O(b^d)
- **Space Complexity**: O(b^d)
- **Optimality**: ✓ Guarantees optimal path (with admissible heuristic)
- **Best For**: Optimal pathfinding with efficiency

## Project Structure

```
MAZE SOLVER/
│
├── app.py                   # Flask backend API server
├── maze_solver.py           # Core algorithm implementation
├── requirements.txt         # Python dependencies
├── PROJECT_REPORT.md        # Comprehensive project report
├── FRONTEND_SETUP.md        # Frontend setup guide
├── README.md                # This file
└── frontend/
    ├── index.html          # Main HTML interface
    ├── styles.css          # Styling
    └── script.js           # Frontend JavaScript
```

## Key Components

### MazeSolver Class
Main class containing:
- Maze representation and validation
- BFS, DFS, and A* algorithm implementations
- Visualization methods
- Performance comparison functionality

### Features
- **Input Validation**: Ensures start and goal positions are valid
- **Path Tracking**: Records and displays exact path coordinates
- **Performance Metrics**: Tracks execution time, nodes explored, path length
- **Visualization**: Console-based maze display with path highlighting

## Performance Metrics

The program tracks and compares:
- Execution time (milliseconds)
- Number of nodes explored
- Path length (number of steps)
- Space complexity
- Maximum queue/stack size

## Educational Value

This project demonstrates:
- Fundamental graph traversal algorithms
- Algorithm complexity analysis
- Heuristic function design
- Data structure selection
- Performance optimization techniques

## Project Report

See `PROJECT_REPORT.md` for detailed analysis including:
- Problem statement
- Algorithm design and pseudocode
- Time and space complexity analysis
- Output and result analysis
- Real-world applications
- Conclusion and future enhancements

## Example Usage Scenarios

### Small Maze (10×10)
```python
Rows: 10
Columns: 10
Start: (0, 0)
Goal: (9, 9)
```

### Complex Maze with Obstacles
The program handles mazes with various wall configurations and finds optimal paths around obstacles.

## Limitations

- Movement restricted to 4-connected neighbors (up, down, left, right)
- Unweighted edges (all moves cost 1)
- Console-based visualization (no GUI)

## Future Enhancements

Possible improvements:
- Weighted edges (Dijkstra's algorithm)
- Graphical user interface
- 3D maze support
- Automatic maze generation
- Parallel algorithm implementations

## License

Educational project for DAA course.

## Author

[Your Name]

## Course

Design and Analysis of Algorithms (DAA)

---

**Note**: This project is designed for educational purposes to demonstrate understanding of pathfinding algorithms and their complexity analysis.

