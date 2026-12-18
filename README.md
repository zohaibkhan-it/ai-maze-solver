# AI Maze Solver (BFS, DFS & A* Search)

A pure Python Artificial Intelligence project that solves grid mazes using three classic pathfinding algorithms and compares their performance side by side.

## Algorithms Implemented
- **BFS (Breadth-First Search)** — Uninformed search using a FIFO queue; guarantees the shortest path in unweighted grids.
- **DFS (Depth-First Search)** — Uninformed search using a LIFO stack; explores deeply first and does not guarantee the shortest path.
- **A* Search (A-Star)** — Informed search using a priority queue and the **Manhattan distance** heuristic `f(n) = g(n) + h(n)`; finds the optimal path while exploring significantly fewer nodes.

## Features
- 3 built-in mazes (`Easy`, `Medium`, and `Hard Open Arena`)
- Terminal visualization showing walls (`#`), explored nodes (`.`), and the final path (`*`)
- Side-by-side comparison table reporting **Path Steps**, **Nodes Explored**, and **Execution Time (ms)**
- Zero external dependencies (uses only Python's standard library: `collections`, `heapq`, `time`)

## How to Run
Make sure Python 3 is installed, then run:

```bash
python maze_solver.py
```

## Menu Options
1. View Current Maze
2. Solve with BFS
3. Solve with DFS
4. Solve with A* Search
5. Compare All 3 Algorithms (Summary Table)
6. Change Maze
0. Exit

## Academic Info
- **Course:** Artificial Intelligence (BS Information Technology)
- **Institution:** University of Malakand
