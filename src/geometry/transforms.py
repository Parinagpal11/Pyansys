"""Affine transforms: Translation, Rotation (Euler), Scale."""
import math
from src.geometry.primitives import Point3D, Vector3D


def translate(point: Point3D, delta: Vector3D) -> Point3D:
    """Translate a point by a vector."""
    return Point3D(point.x + delta.x, point.y + delta.y, point.z + delta.z)


def scale(point: Point3D, sx: float, sy: float, sz: float,
          origin: Point3D = None) -> Point3D:
    """Scale a point relative to an origin (default: world origin)."""
    if origin is None:
        origin = Point3D(0, 0, 0)
    return Point3D(
        origin.x + (point.x - origin.x) * sx,
        origin.y + (point.y - origin.y) * sy,
        origin.z + (point.z - origin.z) * sz,
    )


def rotate_x(point: Point3D, angle_rad: float) -> Point3D:
    """Rotate point around X axis."""
    cos_a = math.cos(angle_rad)
    sin_a = math.sin(angle_rad)
    return Point3D(
        point.x,
        point.y * cos_a - point.z * sin_a,
        point.y * sin_a + point.z * cos_a,
    )


def rotate_y(point: Point3D, angle_rad: float) -> Point3D:
    """Rotate point around Y axis."""
    cos_a = math.cos(angle_rad)
    sin_a = math.sin(angle_rad)
    return Point3D(
        point.x * cos_a + point.z * sin_a,
        point.y,
        -point.x * sin_a + point.z * cos_a,
    )


def rotate_z(point: Point3D, angle_rad: float) -> Point3D:
    """Rotate point around Z axis."""
    cos_a = math.cos(angle_rad)
    sin_a = math.sin(angle_rad)
    return Point3D(
        point.x * cos_a - point.y * sin_a,
        point.x * sin_a + point.y * cos_a,
        point.z,
    )
