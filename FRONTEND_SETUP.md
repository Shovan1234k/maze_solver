# Frontend Setup Guide

## Overview
This project now includes a beautiful web-based frontend for the Maze Solver application. The frontend provides an interactive interface to create mazes, set start/goal positions, and visualize pathfinding algorithms (BFS, DFS, A*) in real-time.

## Features
- 🎨 Modern, responsive UI with gradient design
- 🖱️ Interactive maze editing (click cells to toggle walls)
- 📊 Real-time algorithm visualization
- ⚡ Performance metrics comparison
- 📱 Mobile-friendly responsive design

## Installation

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Flask Backend Server
```bash
python app.py
```
The server will start on `http://localhost:5000`

### 3. Open the Frontend
Open `frontend/index.html` in your web browser, or use a local server:

**Option 1: Direct file open**
- Simply double-click `frontend/index.html` or open it in your browser

**Option 2: Using Python HTTP server (recommended)**
```bash
cd frontend
python -m http.server 8000
```
Then navigate to `http://localhost:8000` in your browser

## Usage

### Creating a Maze
1. **Set Dimensions**: Adjust rows and columns using the input fields
2. **Generate Sample**: Click "Generate Sample Maze" for a pre-built maze
3. **Manual Editing**: Click any cell to toggle walls (black cells)
4. **Clear**: Click "Clear Maze" to reset to an empty maze

### Setting Start and Goal
- Use the input fields in the "Start & Goal" section
- Or manually set coordinates (0-based indexing)

### Running Algorithms
- **BFS**: Breadth-First Search (guarantees shortest path)
- **DFS**: Depth-First Search (may find longer paths)
- **A***: A-Star Algorithm (optimal with heuristic)
- **Compare All**: Runs all three algorithms and compares results

### Viewing Results
- Path visualization appears on the maze (yellow cells)
- Performance metrics shown in the results panel below
- Comparison view shows best algorithm for different metrics

## Project Structure
```
MAZE SOLVER/
├── app.py                 # Flask backend API
├── maze_solver.py         # Core algorithm implementation
├── requirements.txt       # Python dependencies
├── frontend/
│   ├── index.html        # Main HTML file
│   ├── styles.css        # Styling
│   └── script.js         # Frontend logic
└── FRONTEND_SETUP.md      # This file
```

## API Endpoints

The Flask backend provides the following endpoints:

- `GET /api/health` - Health check
- `POST /api/solve` - Solve maze with specific algorithm
- `POST /api/compare` - Compare all algorithms
- `POST /api/generate` - Generate sample maze

## Troubleshooting

### API Not Connected
- Make sure Flask server is running (`python app.py`)
- Check that the server is on `http://localhost:5000`
- Verify CORS is enabled in `app.py`

### Cells Not Clickable
- Ensure JavaScript is enabled in your browser
- Check browser console for errors (F12)

### Maze Not Rendering
- Check browser console for errors
- Verify dimensions are valid (5-50 recommended)

## Browser Compatibility
- Chrome/Edge (recommended)
- Firefox
- Safari
- Modern mobile browsers

## Notes
- Cell size adjusts automatically for different screen sizes
- Maximum recommended maze size: 50x50 for optimal performance
- Start and goal positions cannot be placed on walls

Enjoy exploring pathfinding algorithms! 🚀
