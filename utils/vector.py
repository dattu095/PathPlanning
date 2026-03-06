from __future__ import annotations

import math


class Vector2:
    def __init__(self, x, y):
        self.x: float = float(x)
        self.y: float = float(y)

    def __repr__(self) -> str:
        return f"Vector2({self.x}, {self.y})"

    def __add__(self, other: Vector2) -> Vector2:
        return Vector2(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Vector2) -> Vector2:
        return Vector2(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: float) -> Vector2:
        return Vector2(self.x * scalar, self.y * scalar)

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2):
            return False
        return self.x == other.x and self.y == other.y

    def norm(self) -> float:
        return math.sqrt(self.x**2 + self.y**2)

    def normalize(self) -> Vector2:
        n = self.norm()
        if n == 0:
            return Vector2(0, 0)

        return Vector2(self.x / n, self.y / n)
