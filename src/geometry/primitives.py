"""3D geometry primitives: Point3D, Vector3D, Box, Sphere."""
import math
from dataclasses import dataclass, field
from typing import Tuple


@dataclass
class Point3D:
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0

    def distance_to(self, other: "Point3D") -> float:
        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2 +
            (self.z - other.z) ** 2
        )

    def __add__(self, other: "Point3D") -> "Point3D":
        return Point3D(self.x + other.x, self.y + other.y, self.z + other.z)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Point3D):
            return False
        return (
            abs(self.x - other.x) < 1e-9 and
            abs(self.y - other.y) < 1e-9 and
            abs(self.z - other.z) < 1e-9
        )


@dataclass
class Vector3D:
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0

    def magnitude(self) -> float:
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)

    def normalize(self) -> "Vector3D":
        mag = self.magnitude()
        if mag == 0:
            raise ValueError("Cannot normalize zero vector")
        return Vector3D(self.x / mag, self.y / mag, self.z / mag)

    def dot(self, other: "Vector3D") -> float:
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other: "Vector3D") -> "Vector3D":
        return Vector3D(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x,
        )

    def __add__(self, other: "Vector3D") -> "Vector3D":
        return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)

    def __mul__(self, scalar: float) -> "Vector3D":
        return Vector3D(self.x * scalar, self.y * scalar, self.z * scalar)


@dataclass
class Box:
    """Axis-aligned bounding box."""
    origin: Point3D = field(default_factory=Point3D)
    width: float = 1.0   # x
    height: float = 1.0  # y
    depth: float = 1.0   # z

    def volume(self) -> float:
        return self.width * self.height * self.depth

    def surface_area(self) -> float:
        w, h, d = self.width, self.height, self.depth
        return 2 * (w * h + h * d + d * w)

    def contains_point(self, p: Point3D) -> bool:
        return (
            self.origin.x <= p.x <= self.origin.x + self.width and
            self.origin.y <= p.y <= self.origin.y + self.height and
            self.origin.z <= p.z <= self.origin.z + self.depth
        )

    def intersects(self, other: "Box") -> bool:
        return (
            self.origin.x < other.origin.x + other.width and
            self.origin.x + self.width > other.origin.x and
            self.origin.y < other.origin.y + other.height and
            self.origin.y + self.height > other.origin.y and
            self.origin.z < other.origin.z + other.depth and
            self.origin.z + self.depth > other.origin.z
        )


@dataclass
class Sphere:
    center: Point3D = field(default_factory=Point3D)
    radius: float = 1.0

    def volume(self) -> float:
        return (4 / 3) * math.pi * self.radius ** 3

    def surface_area(self) -> float:
        return 4 * math.pi * self.radius ** 2

    def contains_point(self, p: Point3D) -> bool:
        return self.center.distance_to(p) <= self.radius
