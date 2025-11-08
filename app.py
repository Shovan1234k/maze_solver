"""
Flask Backend API for Maze Solver Frontend
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from maze_solver import MazeSolver, create_sample_maze
import json

# Serve the frontend files from the `frontend` folder so visiting
# http://127.0.0.1:5000/ will load the app's `index.html`.
# static_folder serves files at the root URL (''), so /index.html,
# /script.js, /styles.css etc. are available.
app = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(app)  # Enable CORS for frontend


@app.route('/')
def serve_index():
    """Serve the frontend index page at the app root."""
    return app.send_static_file('index.html')

@app.route('/api/solve', methods=['POST'])
def solve_maze():
    """Solve maze using specified algorithm"""
    try:
        data = request.json
        maze = data.get('maze')
        rows = data.get('rows')
        cols = data.get('cols')
        start = tuple(data.get('start'))
        goal = tuple(data.get('goal'))
        algorithm = data.get('algorithm', 'bfs')
        
        if not maze or not rows or not cols:
            return jsonify({'error': 'Missing required parameters'}), 400
        
        solver = MazeSolver(rows, cols, maze)
        
        # Validate start and goal
        if not solver.is_valid(start[0], start[1]) or solver.maze[start[0]][start[1]] == 1:
            return jsonify({'error': 'Invalid start position'}), 400
        
        if not solver.is_valid(goal[0], goal[1]) or solver.maze[goal[0]][goal[1]] == 1:
            return jsonify({'error': 'Invalid goal position'}), 400
        
        # Run algorithm
        if algorithm == 'bfs':
            path, metrics = solver.bfs(start, goal)
        elif algorithm == 'dfs':
            path, metrics = solver.dfs(start, goal)
        elif algorithm == 'astar':
            path, metrics = solver.astar(start, goal)
        else:
            return jsonify({'error': 'Invalid algorithm'}), 400
        
        # Convert path to list of lists for JSON serialization
        path_list = [list(p) for p in path] if path else None
        
        return jsonify({
            'success': path is not None,
            'path': path_list,
            'metrics': {
                'time': metrics['time'],
                'nodes_explored': metrics['nodes_explored'],
                'path_length': metrics['path_length'],
                'time_ms': metrics['time'] * 1000
            }
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/compare', methods=['POST'])
def compare_algorithms():
    """Compare all algorithms"""
    try:
        data = request.json
        maze = data.get('maze')
        rows = data.get('rows')
        cols = data.get('cols')
        start = tuple(data.get('start'))
        goal = tuple(data.get('goal'))
        
        if not maze or not rows or not cols:
            return jsonify({'error': 'Missing required parameters'}), 400
        
        solver = MazeSolver(rows, cols, maze)
        
        # Validate positions
        if not solver.is_valid(start[0], start[1]) or solver.maze[start[0]][start[1]] == 1:
            return jsonify({'error': 'Invalid start position'}), 400
        
        if not solver.is_valid(goal[0], goal[1]) or solver.maze[goal[0]][goal[1]] == 1:
            return jsonify({'error': 'Invalid goal position'}), 400
        
        results = {}
        
        # Run all algorithms
        for algo_name, algo_func in [('bfs', solver.bfs), ('dfs', solver.dfs), ('astar', solver.astar)]:
            path, metrics = algo_func(start, goal)
            path_list = [list(p) for p in path] if path else None
            
            results[algo_name] = {
                'success': path is not None,
                'path': path_list,
                'metrics': {
                    'time': metrics['time'],
                    'nodes_explored': metrics['nodes_explored'],
                    'path_length': metrics['path_length'],
                    'time_ms': metrics['time'] * 1000
                }
            }
        
        return jsonify(results)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate', methods=['POST'])
def generate_maze():
    """Generate a sample maze"""
    try:
        data = request.json
        size = data.get('size', 10)
        
        maze = create_sample_maze(size)
        
        return jsonify({
            'maze': maze,
            'rows': size,
            'cols': size
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
