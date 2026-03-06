import heapq
import itertools

from utils.vector import Vector2


def astart(start: Vector2, end: Vector2, obstacles: list[Vector2]) -> list[Vector2]:

    obstacles_set = set(obstacles)

    open_heap = []
    counter = itertools.count()

    id_to_node: dict[int, Vector2] = {}

    start_id = next(counter)
    heapq.heappush(open_heap, (0, start_id))
    id_to_node[start_id] = start

    came_from: dict[Vector2, Vector2] = {}
    g_score: dict[Vector2, float] = {start: 0}

    def heuristic(a: Vector2, b: Vector2) -> float:
        return (a - b).norm()  # sqrt((a.x - b.x)^2 + (a.y - b.y)^2)

    def get_neighbors(node: Vector2) -> list[Vector2]:
        directions = [
            Vector2(1, 0),
            Vector2(-1, 0),
            Vector2(0, 1),
            Vector2(0, -1),
        ]

        neighbors = []
        for d in directions:
            neighbor = node + d

            if 0 <= neighbor.x <= 10 and 0 <= neighbor.y <= 10:
                if neighbor not in obstacles_set:
                    neighbors.append(neighbor)

        return neighbors

    while open_heap:
        _, node_id = heapq.heappop(open_heap)
        current = id_to_node[node_id]

        if current == end:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            path.reverse()
            return optimize_path(path)

        for neighbor in get_neighbors(current):
            tentative_g = g_score[current] + 1

            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g

                f_score = tentative_g + heuristic(neighbor, end)

                nid = next(counter)
                heapq.heappush(open_heap, (f_score, nid))
                id_to_node[nid] = neighbor

    return []


def optimize_path(waypoints: list[Vector2]) -> list[Vector2]:
    if len(waypoints) < 3:
        return waypoints

    optimized = [waypoints[0]]

    for i in range(1, len(waypoints) - 1):
        prev = optimized[-1]
        curr = waypoints[i]
        nxt = waypoints[i + 1]

        v1 = curr - prev
        v2 = nxt - curr

        if v1.x * v2.y != v1.y * v2.x:
            optimized.append(curr)

    optimized.append(waypoints[-1])
    return optimized
