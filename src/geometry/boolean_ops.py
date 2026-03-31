"""Boolean operations on axis-aligned boxes (AABB)."""
from typing import Optional
from src.geometry.primitives import Box, Point3D


def intersection(a: Box, b: Box) -> Optional[Box]:
    """Return the intersection box of two AABBs, or None if no overlap."""
    x1 = max(a.origin.x, b.origin.x)
    y1 = max(a.origin.y, b.origin.y)
    z1 = max(a.origin.z, b.origin.z)

    x2 = min(a.origin.x + a.width,  b.origin.x + b.width)
    y2 = min(a.origin.y + a.height, b.origin.y + b.height)
    z2 = min(a.origin.z + a.depth,  b.origin.z + b.depth)

    if x2 <= x1 or y2 <= y1 or z2 <= z1:
        return None

    return Box(
        origin=Point3D(x1, y1, z1),
        width=x2 - x1,
        height=y2 - y1,
        depth=z2 - z1,
    )


def union_bounding_box(a: Box, b: Box) -> Box:
    """Return the smallest AABB containing both boxes."""
    x1 = min(a.origin.x, b.origin.x)
    y1 = min(a.origin.y, b.origin.y)
    z1 = min(a.origin.z, b.origin.z)

    x2 = max(a.origin.x + a.width,  b.origin.x + b.width)
    y2 = max(a.origin.y + a.height, b.origin.y + b.height)
    z2 = max(a.origin.z + a.depth,  b.origin.z + b.depth)

    return Box(
        origin=Point3D(x1, y1, z1),
        width=x2 - x1,
        height=y2 - y1,
        depth=z2 - z1,
    )


def volume_difference(a: Box, b: Box) -> float:
    """Return volume of A minus the overlapping region with B."""
    overlap = intersection(a, b)
    overlap_vol = overlap.volume() if overlap else 0.0
    return a.volume() - overlap_vol
