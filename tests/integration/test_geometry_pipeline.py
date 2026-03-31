"""Integration tests: full geometry pipeline from primitives through transforms to boolean ops."""
import math
import pytest
from src.geometry.primitives import Point3D, Vector3D, Box, Sphere
from src.geometry.transforms import translate, rotate_z, scale
from src.geometry.boolean_ops import intersection, union_bounding_box
from src.utils.tolerance import assert_approx


class TestTransformThenBoolean:
    def test_translate_then_intersect(self):
        a = Box(Point3D(0, 0, 0), 4, 4, 4)
        # Translate b from (3,0,0) — overlaps a by 1 unit in x
        origin_b = translate(Point3D(3, 0, 0), Vector3D(0, 0, 0))
        b = Box(origin_b, 4, 4, 4)
        result = intersection(a, b)
        assert result is not None
        assert_approx(result.volume(), 16.0, label="overlap_volume")

    def test_scale_then_contains(self):
        sphere = Sphere(Point3D(0, 0, 0), 5.0)
        p = Point3D(3, 0, 0)
        scaled = scale(p, 2, 1, 1)  # moves to (6,0,0) — outside sphere
        assert not sphere.contains_point(scaled)

    def test_rotate_then_translate_roundtrip(self):
        p = Point3D(1, 0, 0)
        rotated = rotate_z(p, math.pi / 2)      # -> (0, 1, 0)
        moved   = translate(rotated, Vector3D(0, -1, 0))  # -> (0, 0, 0)
        assert abs(moved.x) < 1e-9
        assert abs(moved.y) < 1e-9
        assert abs(moved.z) < 1e-9

    def test_union_then_volume(self):
        a = Box(Point3D(0, 0, 0), 2, 2, 2)
        b = Box(Point3D(2, 0, 0), 2, 2, 2)
        u = union_bounding_box(a, b)
        # Bounding box of side-by-side cubes = 4x2x2 = 16
        assert_approx(u.volume(), 16.0, label="union_bb_volume")

    @pytest.mark.parametrize("angle", [0, math.pi/6, math.pi/4, math.pi/2, math.pi])
    def test_rotation_preserves_distance(self, angle):
        """Rotation should not change distance from origin."""
        p = Point3D(3, 4, 0)
        rotated = rotate_z(p, angle)
        dist_before = Point3D(0,0,0).distance_to(p)
        dist_after  = Point3D(0,0,0).distance_to(rotated)
        assert_approx(dist_before, dist_after, tol=1e-9, label=f"angle={angle:.3f}")
