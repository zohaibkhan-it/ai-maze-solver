"""
AI Maze Solver & Pathfinding Comparison Tool
Algorithms: Breadth-First Search (BFS), Depth-First Search (DFS), and A* Search
Author: Muhammad Zohaib Khan (BS Information Technology)
Course: Artificial Intelligence
"""

from collections import deque
import heapq
import time


# ---------------------------------------------------------
# Built-in Mazes (S = Start, G = Goal, # = Wall, ' ' = Path)
# ---------------------------------------------------------
MAZES = {
    "1": (
        "Easy Maze (7x11)",
        [
            "###########",
            "#S  #     #",
            "# # # ### #",
            "# #   #   #",
            "# ### # # #",
            "#        G#",
            "###########",
        ],
    ),
    "2": (
        "Medium Maze (11x15)",
        [
            "###############",
            "#S    #       #",
            "##### # ##### #",
            "#     # #     #",
            "# ##### # #####",
            "#       #     #",
            "### ######### #",
            "#   #         #",
            "# # # # #######",
            "# #   #      G#",
            "###############",
        ],
    ),
    "3": (
        "Hard Open Arena (11x19 - Best for A* Demo)",
        [
            "###################",
            "#S                #",
            "#  #####    ###   #",
            "#      #      #   #",
            "#  #   #  #   #   #",
            "#  #   #  #   #   #",
            "#  #      #       #",
            "#  #####  #####   #",
            "#         #       #",
            "#             #  G#",
            "###################",
        ],
    ),
}


# ---------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------
def find_point(maze, symbol):
    """Find the (row, col) coordinates of a symbol in the maze."""
    for r, row in enumerate(maze):
        for c, cell in enumerate(row):
            if cell == symbol:
                return (r, c)
    return None


def get_neighbors(maze, position):
    """Return valid adjacent (non-wall) positions: Right, Down, Left, Up."""
    rows, cols = len(maze), len(maze[0])
    r, c = position
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    neighbors = []

    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] != "#":
            neighbors.append((nr, nc))
    return neighbors


def manhattan_distance(a, b):
    """Heuristic function h(n): Manhattan distance between two grid cells."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def reconstruct_path(parent, start, goal):
    """Backtrack from goal to start using parent pointers to build the path."""
    path = []
    current = goal
    while current is not None:
        path.append(current)
        current = parent.get(current)
    path.reverse()
    return path if path and path[0] == start else []


def display_maze(maze, path=None, explored=None):
    """Print the maze with optional explored nodes (.) and final path (*)."""
    path_set = set(path) if path else set()
    explored_set = set(explored) if explored else set()

    print()
    for r, row in enumerate(maze):
        line = []
        for c, cell in enumerate(row):
            pos = (r, c)
            if cell in ("S", "G", "#"):
                line.append(cell)
            elif pos in path_set:
                line.append("*")
            elif pos in explored_set:
                line.append(".")
            else:
                line.append(" ")
        print("  " + "".join(line))
    print("\n  Legend: S = Start | G = Goal | # = Wall | * = Final Path | . = Explored\n")


# ---------------------------------------------------------
# AI Search Algorithms
# ---------------------------------------------------------
def bfs(maze, start, goal):
    """Breadth-First Search (Uninformed) - Guarantees shortest path."""
    start_time = time.perf_counter()
    queue = deque([start])
    visited = {start}
    parent = {start: None}
    explored = []

    while queue:
        current = queue.popleft()
        explored.append(current)

        if current == goal:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return reconstruct_path(parent, start, goal), explored, elapsed_ms

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    elapsed_ms = (time.perf_counter() - start_time) * 1000
    return [], explored, elapsed_ms


def dfs(maze, start, goal):
    """Depth-First Search (Uninformed) - Explores deeply; not always optimal."""
    start_time = time.perf_counter()
    stack = [start]
    visited = {start}
    parent = {start: None}
    explored = []

    while stack:
        current = stack.pop()
        explored.append(current)

        if current == goal:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return reconstruct_path(parent, start, goal), explored, elapsed_ms

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    elapsed_ms = (time.perf_counter() - start_time) * 1000
    return [], explored, elapsed_ms


def a_star(maze, start, goal):
    """A* Search (Informed) - Uses f(n) = g(n) + h(n) with Manhattan heuristic."""
    start_time = time.perf_counter()
    open_heap = []
    counter = 0
    heapq.heappush(open_heap, (manhattan_distance(start, goal), counter, start))

    g_score = {start: 0}
    parent = {start: None}
    closed_set = set()
    explored = []

    while open_heap:
        _, _, current = heapq.heappop(open_heap)
        if current in closed_set:
            continue

        closed_set.add(current)
        explored.append(current)

        if current == goal:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return reconstruct_path(parent, start, goal), explored, elapsed_ms

        for neighbor in get_neighbors(maze, current):
            if neighbor in closed_set:
                continue

            tentative_g = g_score[current] + 1
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                g_score[neighbor] = tentative_g
                f_score = tentative_g + manhattan_distance(neighbor, goal)
                parent[neighbor] = current
                counter += 1
                heapq.heappush(open_heap, (f_score, counter, neighbor))

    elapsed_ms = (time.perf_counter() - start_time) * 1000
    return [], explored, elapsed_ms


# ---------------------------------------------------------
# Output & Comparison Functions
# ---------------------------------------------------------
def run_single_algorithm(name, func, maze, maze_name):
    """Run one search algorithm and print its visual result and metrics."""
    start = find_point(maze, "S")
    goal = find_point(maze, "G")
    if start is None or goal is None:
        print("\n[Error] Maze must contain both 'S' (Start) and 'G' (Goal).")
        return

    path, explored, elapsed_ms = func(maze, start, goal)

    print(f"\n--- {name} Result on {maze_name} ---")
    if path:
        display_maze(maze, path=path, explored=explored)
        print(f"  Status         : Path Found")
        print(f"  Path Steps     : {len(path) - 1}")
        print(f"  Nodes Explored : {len(explored)}")
        print(f"  Execution Time : {elapsed_ms:.4f} ms")
    else:
        display_maze(maze, explored=explored)
        print("  Status         : No Path Found")


def compare_all_algorithms(maze, maze_name):
    """Compare BFS, DFS, and A* side by side on the selected maze."""
    start = find_point(maze, "S")
    goal = find_point(maze, "G")
    if start is None or goal is None:
        print("\n[Error] Maze must contain both 'S' (Start) and 'G' (Goal).")
        return

    algorithms = [
        ("BFS", "Uninformed", bfs),
        ("DFS", "Uninformed", dfs),
        ("A* (Manhattan)", "Informed", a_star),
    ]

    results = []
    for name, algo_type, func in algorithms:
        path, explored, elapsed_ms = func(maze, start, goal)
        steps = len(path) - 1 if path else None
        results.append(
            {
                "name": name,
                "type": algo_type,
                "steps": steps,
                "explored": len(explored),
                "time_ms": elapsed_ms,
                "path": path,
            }
        )

    border = "+--------------------+--------------+-------------+----------------+-----------+"
    print(f"\nComparison on: {maze_name}")
    print(border)
    print(
        f"| {'Algorithm':<18} | {'Search Type':<12} | {'Path Steps':<11} "
        f"| {'Nodes Explored':<14} | {'Time (ms)':<9} |"
    )
    print(border)

    for res in results:
        steps_str = str(res["steps"]) if res["steps"] is not None else "No Path"
        print(
            f"| {res['name']:<18} | {res['type']:<12} | {steps_str:<11} "
            f"| {res['explored']:<14} | {res['time_ms']:<9.4f} |"
        )
    print(border)

    valid = [r for r in results if r["steps"] is not None]
    if valid:
        min_steps = min(r["steps"] for r in valid)
        best_path_algos = [r["name"] for r in valid if r["steps"] == min_steps]
        min_explored = min(r["explored"] for r in valid)
        most_efficient_algos = [r["name"] for r in valid if r["explored"] == min_explored]

        print(f"  Shortest Path ({min_steps} steps)     : {', '.join(best_path_algos)}")
        print(f"  Fewest Nodes ({min_explored} nodes)    : {', '.join(most_efficient_algos)}\n")


def select_maze():
    """Let the user choose one of the built-in mazes."""
    print("\nSelect a Maze:")
    for key, (name, _) in MAZES.items():
        print(f"  {key}. {name}")
    while True:
        choice = input("Enter maze number (1-3): ").strip()
        if choice in MAZES:
            return MAZES[choice]
        print("Invalid choice. Please enter 1, 2, or 3.")


def main():
    print("=" * 55)
    print("   AI MAZE SOLVER: BFS, DFS & A* SEARCH VISUALIZER")
    print("=" * 55)

    maze_name, current_maze = MAZES["3"]  # Default: Hard Open Arena

    while True:
        print(f"\nCurrent Maze: {maze_name}")
        print("  1. View Current Maze")
        print("  2. Solve with BFS (Breadth-First Search)")
        print("  3. Solve with DFS (Depth-First Search)")
        print("  4. Solve with A* Search (Manhattan Heuristic)")
        print("  5. Compare All 3 Algorithms (Summary Table)")
        print("  6. Change Maze (Easy / Medium / Hard)")
        print("  0. Exit")

        choice = input("\nChoose an option (0-6): ").strip()

        if choice == "1":
            display_maze(current_maze)
        elif choice == "2":
            run_single_algorithm("BFS (Breadth-First Search)", bfs, current_maze, maze_name)
        elif choice == "3":
            run_single_algorithm("DFS (Depth-First Search)", dfs, current_maze, maze_name)
        elif choice == "4":
            run_single_algorithm("A* Search (Manhattan Heuristic)", a_star, current_maze, maze_name)
        elif choice == "5":
            compare_all_algorithms(current_maze, maze_name)
        elif choice == "6":
            maze_name, current_maze = select_maze()
            display_maze(current_maze)
        elif choice == "0":
            print("\nExiting AI Maze Solver. Goodbye!\n")
            break
        else:
            print("\nInvalid option! Please enter a number between 0 and 6.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram stopped by user.\n")
