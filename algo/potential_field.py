from utils.vector import Vector2


def potential_field_path(
    waypoints: list[Vector2],
    obstacles: list[Vector2],
    step_size: float = 0.02,
    k_att: float = 1.0,
    k_rep: float = 5.0,
    influence_radius: float = 1.0,
) -> list[Vector2]:
    if not waypoints:
        return []

    smooth_path = [waypoints[0]]
    current = waypoints[0]

    waypoint_index = 1

    while waypoint_index < len(waypoints):
        goal = waypoints[waypoint_index]

        if (goal - current).norm() < 0.3:
            waypoint_index += 1
            continue

        F_att = (goal - current) * k_att

        F_rep = Vector2(0, 0)

        for obs in obstacles:
            diff = current - obs
            d = diff.norm()

            if d < influence_radius and d > 0:
                rep_mag = k_rep * (1 / d - 1 / influence_radius) / (d * d)
                F_rep += diff.normalize() * rep_mag

        F_total = F_att + F_rep

        if F_total.norm() == 0:
            break

        move = F_total.normalize() * step_size
        current = current + move

        smooth_path.append(current)

    return smooth_path
