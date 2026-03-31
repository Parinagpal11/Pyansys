"""Unit tests for geometry primitives."""
import math
import pytest
from src.geometry.primitives import Point3D, Vector3D, Box, Sphere


class TestPoint3D:
    def test_default_origin(self):
        p = Point3D()
        assert p.x == 0 and p.y == 0 and p.z == 0

    def test_distance_zero(self):
        p = Point3D(1, 2, 3)
        assert p.distance_to(p) == 0.0

    def test_distance_known(self):
        a = Point3D(0, 0, 0)
        b = Point3D(3, 4, 0)
        assert abs(a.distance_to(b) - 5.0) < 1e-9

    def test_add(self):
        a = Point3D(1, 2, 3)
        b = Point3D(4, 5, 6)
        assert a + b == Point3D(5, 7, 9)

    def test_equality_tolerance(self):
        a = Point3D(0.1 + 0.2, 0, 0)
        b = Point3D(0.3, 0, 0)
        assert a == b


class TestVector3D:
    def test_magnitude(self):
        v = Vector3D(3, 4, 0)
        assert abs(v.magnitude() - 5.0) < 1e-9

    def test_normalize(self):
        v = Vector3D(0, 0, 5).normalize()
        assert abs(v.magnitude() - 1.0) < 1e-9

    def test_normalize_zero_raises(self):
        with pytest.raises(ValueError):
            Vector3D(0, 0, 0).normalize()

    def test_dot_product(self):
        a = Vector3D(1, 0, 0)
        b = Vector3D(0, 1, 0)
        assert a.dot(b) == 0.0

    def test_cross_product(self):
        i = Vector3D(1, 0, 0)
        j = Vector3D(0, 1, 0)
        k = i.cross(j)
        assert abs(k.x - 0) < 1e-9
        assert abs(k.y - 0) < 1e-9
        assert abs(k.z - 1) < 1e-9

    @pytest.mark.parametrize("v,scalar,expected", [
        (Vector3D(1, 2, 3), 2.0, Vector3D(2, 4, 6)),
        (Vector3D(1, 1, 1), 0.0, Vector3D(0, 0, 0)),
        (Vector3D(3, 6, 9), 1/3, Vector3D(1, 2, 3)),
    ])
    def test_scalar_multiply(self, v, scalar, expected):
        result = v * scalar
        assert abs(result.x - expected.x) < 1e-9
        assert abs(result.y - expected.y) < 1e-9
        assert abs(result.z - expected.z) < 1e-9


class TestBox:
    def test_volume(self):
        b = Box(Point3D(), 2, 3, 4)
        assert abs(b.volume() - 24.0) < 1e-9

    def test_surface_area(self):
        b = Box(Point3D(), 1, 1, 1)
        assert abs(b.surface_area() - 6.0) < 1e-9

    def test_contains_point_inside(self):
        b = Box(Point3D(0, 0, 0), 10, 10, 10)
        assert b.contains_point(Point3D(5, 5, 5))

    def test_contains_point_outside(self):
        b = Box(Point3D(0, 0, 0), 5, 5, 5)
        assert not b.contains_point(Point3D(6, 0, 0))

    def test_intersects_true(self):
        a = Box(Point3D(0, 0, 0), 5, 5, 5)
        b = Box(Point3D(3, 3, 3), 5, 5, 5)
        assert a.intersects(b)

    def test_intersects_false(self):
        a = Box(Point3D(0, 0, 0), 2, 2, 2)
        b = Box(Point3D(5, 5, 5), 2, 2, 2)
        assert not a.intersects(b)


class TestSphere:
    def test_volume(self):
        s = Sphere(Point3D(), 1.0)
        assert abs(s.volume() - (4/3) * math.pi) < 1e-9

    def test_surface_area(self):
        s = Sphere(Point3D(), 1.0)
        assert abs(s.surface_area() - 4 * math.pi) < 1e-9

    def test_contains_point(self):
        s = Sphere(Point3D(0, 0, 0), 5.0)
        assert s.contains_point(Point3D(3, 4, 0))
        assert not s.contains_point(Point3D(5, 5, 0))
