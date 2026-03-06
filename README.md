# Path Planning 
A simple **2D path-planning demo** that combines:

- **A\*** search for waypoint generation
- **Potential Field smoothing** for generating a smooth trajectory
- **Matplotlib visualization** of the resulting path

The planner computes a path from a start position to a goal while avoiding obstacles on a grid, then smooths the path using attractive and repulsive forces.

---

## Features

- Grid-based **A\*** path planning
- **Potential field** path smoothing
- Simple **Vector2 math utilities**
- **Matplotlib visualization** of:
  - Obstacles
  - Raw A* waypoints
  - Smoothed trajectory
  - Start and goal

---

## Project Structure

```
pathplanning/
│
├── algo/
│ ├── astar.py # A* pathfinding implementation
│ └── potential_field.py # Potential field smoothing
│
├── utils/
│ └── vector.py # Vector2 utility class
│
├── main.py # Example path planning + visualization
├── pyproject.toml # Project configuration
├── uv.lock # uv dependency lock file
└── .python-version
```

---

## Requirements

- Python **3.12+**
- **uv** (for dependency management)

Install uv if you don't have it:
``` bash
pip install uv
```

or

``` bash
curl -Ls https://astral.sh/uv/install.sh | sh
```

---

## Installation

Clone the repository:
``` bash
git clone https://github.com/dattu095/PathPlanning.git
cd PathPlanning
```
Install dependencies using uv:
``` bash
uv sync
```
This will install all dependencies.

---

## Running the Project

Run the demo:
``` bash
uv run main.py
```
This will:
1. Generate A* waypoints
2. Smooth them using a potential field
3. Display the result using Matplotlib

---
## Example
The demo in `main.py` uses:
``` python
START = Vector2(1, 0)
END = Vector2(4, 4)

OBSTACLES = [Vector2(1, 1)]
```

### output:
The planner generates A* waypoints and then smooths them using a potential field.  
Below is an example visualization of the generated path.

![Path Planning Output](docs/output_plot.png)

Legend:
- 🟡 Yellow square — obstacle
- 🔵 Blue points — A* waypoints
- 📈 Blue line — smoothed trajectory
- 🟢 Green point — goal
- 🟠 Orange point — start

---

## Future Improvements

Possible extensions:

- Dynamic obstacles
- Continuous A*
- RRT / RRT*
- Better potential field tuning
- ROS integration
- Real robot navigation