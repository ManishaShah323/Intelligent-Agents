import numpy as np
import matplotlib.pyplot as plt

# 0 = path, 1 = wall
maze = np.array([
    [1,0,1,1,1,1,1,1,1,0,1,1],
    [1,0,1,1,1,1,1,1,1,0,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,1,1,1,1,0,1],
    [1,0,1,0,0,0,0,0,0,1,1,1],
    [1,0,0,0,1,1,1,1,1,1,1,1],
    [1,0,1,0,1,1,1,0,1,1,1,1],
    [1,0,1,0,0,0,1,0,1,1,1,1],
    [1,0,1,1,1,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,1,1,1,1,0,1],
    [0,0,1,1,1,1,1,0,0,0,0,1]
], dtype=int)

start = (10, 0)
goal = (6, 7)

rows, cols = maze.shape

# ------------------------------
# Step 1: Find nodes (all paths)
# ------------------------------
nodes = [(r, c) for r in range(rows) for c in range(cols) if maze[r][c] == 0]

# ------------------------------
# Step 2: Find neighbors
# ------------------------------
def get_neighbors(node):
    r, c = node
    directions = [(-1,0), (1,0), (0,-1), (0,1)]  # up, down, left, right
    neighbors = []
    
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == 0:
            neighbors.append((nr, nc))
    
    return neighbors

# ------------------------------
# Step 3: Create graph
# ------------------------------
graph = {node: get_neighbors(node) for node in nodes}

# ------------------------------
# Step 4: DFS Algorithm
# ------------------------------
def dfs(graph, start, goal):
    stack = [(start, [start])]  # (current_node, path)
    visited = set()

    while stack:
        current, path = stack.pop()

        if current == goal:
            return path

        if current not in visited:
            visited.add(current)

            for neighbor in graph[current]:
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))

    return None

path = dfs(graph, start, goal)

# ------------------------------
# Step 5: Display path
# ------------------------------
fig, ax = plt.subplots(figsize=(8,7))
ax.imshow(maze, cmap="gray_r")

# Draw grid
ax.set_xticks(np.arange(-0.5, cols, 1), minor=True)
ax.set_yticks(np.arange(-0.5, rows, 1), minor=True)
ax.grid(which="minor", color="gray", linestyle="-", linewidth=0.8)
ax.tick_params(which="minor", bottom=False, left=False)

# Plot path
if path:
    for r, c in path:
        ax.text(c, r, ".", ha='center', va='center', color='green')

# Mark start and goal
ax.text(start[1], start[0], "A", color="blue", ha="center", va="center", fontsize=14, fontweight="bold")
ax.text(goal[1], goal[0], "B", color="red", ha="center", va="center", fontsize=14, fontweight="bold")

ax.set_title("DFS Path in Maze")
ax.set_xticks([])
ax.set_yticks([])

plt.show()

# Print path
print("DFS Path:")
print(path)