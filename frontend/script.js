// API Configuration
const API_BASE_URL = 'http://127.0.0.1:5000/api';

// Global state
let maze = [];
let rows = 15;
let cols = 15;
let start = [0, 0];
let goal = [14, 14];
let currentPath = null;
let currentAlgorithm = null;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    initializeMaze();
    setupEventListeners();
    checkAPIHealth();
});

function checkAPIHealth() {
    fetch(`${API_BASE_URL}/health`)
        .then(response => response.json())
        .then(data => {
            updateStatus('API connected', 'success');
        })
        .catch(error => {
            updateStatus('API not connected. Please start the Flask server (python app.py)', 'error');
        });
}

function initializeMaze() {
    rows = parseInt(document.getElementById('rows').value) || 15;
    cols = parseInt(document.getElementById('cols').value) || 15;
    maze = Array(rows).fill().map(() => Array(cols).fill(0));
    renderMaze();
}

function setupEventListeners() {
    // Configuration buttons
    document.getElementById('generateBtn').addEventListener('click', generateSampleMaze);
    document.getElementById('clearBtn').addEventListener('click', clearMaze);
    
    // Dimension inputs
    document.getElementById('rows').addEventListener('change', updateDimensions);
    document.getElementById('cols').addEventListener('change', updateDimensions);
    
    // Start/Goal inputs
    document.getElementById('startRow').addEventListener('change', updateStart);
    document.getElementById('startCol').addEventListener('change', updateStart);
    document.getElementById('goalRow').addEventListener('change', updateGoal);
    document.getElementById('goalCol').addEventListener('change', updateGoal);
    
    // Algorithm buttons
    document.querySelectorAll('.btn-algo').forEach(btn => {
        btn.addEventListener('click', () => {
            const algorithm = btn.dataset.algo;
            if (algorithm === 'compare') {
                compareAllAlgorithms();
            } else {
                solveMaze(algorithm);
            }
        });
    });
}

function updateDimensions() {
    const newRows = parseInt(document.getElementById('rows').value) || 15;
    const newCols = parseInt(document.getElementById('cols').value) || 15;
    
    if (newRows !== rows || newCols !== cols) {
        rows = newRows;
        cols = newCols;
        
        // Adjust start/goal if out of bounds
        if (start[0] >= rows) start[0] = rows - 1;
        if (start[1] >= cols) start[1] = cols - 1;
        if (goal[0] >= rows) goal[0] = rows - 1;
        if (goal[1] >= cols) goal[1] = cols - 1;
        
        // Update input fields
        document.getElementById('startRow').max = rows - 1;
        document.getElementById('startCol').max = cols - 1;
        document.getElementById('goalRow').max = rows - 1;
        document.getElementById('goalCol').max = cols - 1;
        
        // Resize maze
        if (newRows > rows) {
            for (let i = maze.length; i < newRows; i++) {
                maze.push(Array(newCols).fill(0));
            }
        } else {
            maze = maze.slice(0, newRows);
        }
        
        maze = maze.map(row => {
            if (row.length < newCols) {
                return [...row, ...Array(newCols - row.length).fill(0)];
            } else if (row.length > newCols) {
                return row.slice(0, newCols);
            }
            return row;
        });
        
        renderMaze();
    }
}

function updateStart() {
    start = [
        parseInt(document.getElementById('startRow').value) || 0,
        parseInt(document.getElementById('startCol').value) || 0
    ];
    renderMaze();
}

function updateGoal() {
    goal = [
        parseInt(document.getElementById('goalRow').value) || rows - 1,
        parseInt(document.getElementById('goalCol').value) || cols - 1
    ];
    renderMaze();
}

function generateSampleMaze() {
    const size = Math.max(rows, cols);
    updateStatus('Generating maze...', 'loading');
    
    fetch(`${API_BASE_URL}/generate`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ size: size })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            updateStatus(`Error: ${data.error}`, 'error');
            return;
        }
        
        // Resize to match current dimensions
        maze = Array(rows).fill().map((_, i) => {
            if (i < data.maze.length) {
                return Array(cols).fill().map((_, j) => {
                    if (j < data.maze[i].length) {
                        return data.maze[i][j];
                    }
                    return 0;
                });
            }
            return Array(cols).fill(0);
        });
        
        renderMaze();
        updateStatus('Maze generated successfully', 'success');
    })
    .catch(error => {
        updateStatus(`Error: ${error.message}`, 'error');
    });
}

function clearMaze() {
    maze = Array(rows).fill().map(() => Array(cols).fill(0));
    currentPath = null;
    currentAlgorithm = null;
    renderMaze();
    updateStatus('Maze cleared', 'success');
    document.getElementById('results').innerHTML = '';
}

function renderMaze() {
    const grid = document.getElementById('mazeGrid');
    grid.style.gridTemplateColumns = `repeat(${cols}, 1fr)`;
    grid.innerHTML = '';
    
    for (let i = 0; i < rows; i++) {
        for (let j = 0; j < cols; j++) {
            const cell = document.createElement('div');
            cell.className = 'cell';
            cell.dataset.row = i;
            cell.dataset.col = j;
            
            // Set cell type
            if (i === start[0] && j === start[1]) {
                cell.classList.add('start');
            } else if (i === goal[0] && j === goal[1]) {
                cell.classList.add('goal');
            } else if (maze[i][j] === 1) {
                cell.classList.add('wall');
            } else if (currentPath && isInPath(i, j)) {
                cell.classList.add('path');
            }
            
            // Click handler
            cell.addEventListener('click', () => toggleWall(i, j));
            
            grid.appendChild(cell);
        }
    }
}

function isInPath(row, col) {
    if (!currentPath) return false;
    return currentPath.some(([r, c]) => r === row && c === col) &&
           !(row === start[0] && col === start[1]) &&
           !(row === goal[0] && col === goal[1]);
}

function toggleWall(row, col) {
    // Don't allow walls on start/goal
    if ((row === start[0] && col === start[1]) || 
        (row === goal[0] && col === goal[1])) {
        return;
    }
    
    maze[row][col] = maze[row][col] === 1 ? 0 : 1;
    currentPath = null;
    currentAlgorithm = null;
    renderMaze();
    document.getElementById('results').innerHTML = '';
}

function solveMaze(algorithm) {
    currentAlgorithm = algorithm;
    updateStatus(`Solving with ${algorithm.toUpperCase()}...`, 'loading');
    
    fetch(`${API_BASE_URL}/solve`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            maze: maze,
            rows: rows,
            cols: cols,
            start: start,
            goal: goal,
            algorithm: algorithm
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            updateStatus(`Error: ${data.error}`, 'error');
            return;
        }
        
        if (data.success) {
            currentPath = data.path;
            renderMaze();
            displayResults(algorithm, data);
            updateStatus(`Path found! Length: ${data.metrics.path_length} steps`, 'success');
        } else {
            currentPath = null;
            renderMaze();
            updateStatus('No path found', 'error');
            displayNoPath(algorithm);
        }
    })
    .catch(error => {
        updateStatus(`Error: ${error.message}`, 'error');
    });
}

function compareAllAlgorithms() {
    updateStatus('Comparing all algorithms...', 'loading');
    currentAlgorithm = null;
    
    fetch(`${API_BASE_URL}/compare`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            maze: maze,
            rows: rows,
            cols: cols,
            start: start,
            goal: goal
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            updateStatus(`Error: ${data.error}`, 'error');
            return;
        }
        
        displayComparisonResults(data);
        
        // Find best algorithm
        const successful = Object.entries(data).filter(([_, result]) => result.success);
        if (successful.length > 0) {
            const bestTime = successful.reduce((best, [name, result]) => 
                result.metrics.time < best.metrics.time ? {name, result} : best
            , {name: '', result: {metrics: {time: Infinity}}});
            
            updateStatus(`Comparison complete! Fastest: ${bestTime.name.toUpperCase()}`, 'success');
        } else {
            updateStatus('No path found with any algorithm', 'error');
        }
    })
    .catch(error => {
        updateStatus(`Error: ${error.message}`, 'error');
    });
}

function displayResults(algorithm, data) {
    const resultsDiv = document.getElementById('results');
    const algoName = algorithm.toUpperCase();
    
    resultsDiv.innerHTML = `
        <h2>Results: ${algoName}</h2>
        <div class="results-grid">
            <div class="result-card ${data.success ? 'success' : 'failed'}">
                <h3>${algoName} Algorithm</h3>
                <div class="metric">
                    <span class="metric-label">Status:</span>
                    <span class="metric-value">${data.success ? '✓ Path Found' : '✗ No Path'}</span>
                </div>
                ${data.success ? `
                    <div class="metric">
                        <span class="metric-label">Path Length:</span>
                        <span class="metric-value">${data.metrics.path_length} steps</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Nodes Explored:</span>
                        <span class="metric-value">${data.metrics.nodes_explored}</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Execution Time:</span>
                        <span class="metric-value">${data.metrics.time_ms.toFixed(4)} ms</span>
                    </div>
                ` : ''}
            </div>
        </div>
    `;
}

function displayNoPath(algorithm) {
    const resultsDiv = document.getElementById('results');
    const algoName = algorithm.toUpperCase();
    
    resultsDiv.innerHTML = `
        <h2>Results: ${algoName}</h2>
        <div class="results-grid">
            <div class="result-card failed">
                <h3>${algoName} Algorithm</h3>
                <div class="metric">
                    <span class="metric-label">Status:</span>
                    <span class="metric-value">✗ No Path Found</span>
                </div>
            </div>
        </div>
    `;
}

function displayComparisonResults(data) {
    const resultsDiv = document.getElementById('results');
    const algorithmNames = {
        'bfs': 'BFS (Breadth-First Search)',
        'dfs': 'DFS (Depth-First Search)',
        'astar': 'A* (A-Star Algorithm)'
    };
    
    let html = '<h2>Algorithm Comparison</h2><div class="results-grid">';
    
    for (const [algo, result] of Object.entries(data)) {
        const success = result.success;
        html += `
            <div class="result-card ${success ? 'success' : 'failed'}">
                <h3>${algorithmNames[algo]}</h3>
                <div class="metric">
                    <span class="metric-label">Status:</span>
                    <span class="metric-value">${success ? '✓ Path Found' : '✗ No Path'}</span>
                </div>
                ${success ? `
                    <div class="metric">
                        <span class="metric-label">Path Length:</span>
                        <span class="metric-value">${result.metrics.path_length} steps</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Nodes Explored:</span>
                        <span class="metric-value">${result.metrics.nodes_explored}</span>
                    </div>
                    <div class="metric">
                        <span class="metric-label">Execution Time:</span>
                        <span class="metric-value">${result.metrics.time_ms.toFixed(4)} ms</span>
                    </div>
                ` : `
                    <div class="metric">
                        <span class="metric-label">Nodes Explored:</span>
                        <span class="metric-value">${result.metrics.nodes_explored}</span>
                    </div>
                `}
            </div>
        `;
    }
    
    html += '</div>';
    
    // Add best algorithm summary
    const successful = Object.entries(data).filter(([_, r]) => r.success);
    if (successful.length > 0) {
        const bestTime = successful.reduce((best, [name, result]) => 
            result.metrics.time < best.metrics.time ? {name, result} : best
        , {name: '', result: {metrics: {time: Infinity}}});
        
        const bestNodes = successful.reduce((best, [name, result]) => 
            result.metrics.nodes_explored < best.metrics.nodes_explored ? {name, result} : best
        , {name: '', result: {metrics: {nodes_explored: Infinity}}});
        
        const bestPath = successful.reduce((best, [name, result]) => 
            result.metrics.path_length < best.metrics.path_length ? {name, result} : best
        , {name: '', result: {metrics: {path_length: Infinity}}});
        
        html += `
            <div class="result-card" style="margin-top: 20px; border-left-color: #667eea;">
                <h3>Best Performance</h3>
                <div class="metric">
                    <span class="metric-label">Fastest:</span>
                    <span class="metric-value">${bestTime.name.toUpperCase()} (${bestTime.result.metrics.time_ms.toFixed(4)} ms)</span>
                </div>
                <div class="metric">
                    <span class="metric-label">Most Efficient (Nodes):</span>
                    <span class="metric-value">${bestNodes.name.toUpperCase()} (${bestNodes.result.metrics.nodes_explored} nodes)</span>
                </div>
                <div class="metric">
                    <span class="metric-label">Shortest Path:</span>
                    <span class="metric-value">${bestPath.name.toUpperCase()} (${bestPath.result.metrics.path_length} steps)</span>
                </div>
            </div>
        `;
    }
    
    resultsDiv.innerHTML = html;
}

function updateStatus(message, type = '') {
    const statusDiv = document.getElementById('status');
    statusDiv.textContent = message;
    statusDiv.className = `status ${type}`;
}
