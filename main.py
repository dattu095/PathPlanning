import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap

from algo.astar import astart
from algo.potential_field import potential_field_path
from utils.vector import Vector2

START = Vector2(1, 0)
END = Vector2(4, 4)

OBSTACLES = [Vector2(1, 1)]

WAYPOINTS = astart(START, END, OBSTACLES)
print(WAYPOINTS)
SMOOTH = potential_field_path(WAYPOINTS, OBSTACLES)
print(SMOOTH)

obs_x = [o.x for o in OBSTACLES]
obs_y = [o.y for o in OBSTACLES]

wp_x = [w.x for w in WAYPOINTS]
wp_y = [w.y for w in WAYPOINTS]

sm_x = [s.x for s in SMOOTH]
sm_y = [s.y for s in SMOOTH]

grid_size = 6
grid = np.zeros((grid_size, grid_size))

for o in OBSTACLES:
    if 0 <= int(o.x) < grid_size and 0 <= int(o.y) < grid_size:
        grid[int(o.y)][int(o.x)] = 0.5

cmap = ListedColormap(["white", "yellow"])

plt.figure()
plt.imshow(grid, origin="lower", cmap=cmap)

plt.scatter(wp_x, wp_y)

plt.plot(sm_x, sm_y)

plt.scatter(START.x, START.y)
plt.scatter(END.x, END.y)

plt.title("A* + Potential Field Planner")
plt.xlabel("X")
plt.ylabel("Y")

plt.xlim(-0.5, grid_size - 0.5)
plt.ylim(-0.5, grid_size - 0.5)

plt.gca().set_aspect("equal", adjustable="box")

plt.grid(True)

plt.show()
