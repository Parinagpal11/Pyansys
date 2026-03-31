"""Unit tests for coordinate transforms."""
import math
import pytest
from src.geometry.primitives import Point3D, Vector3D
from src.geometry.transforms import translate, scale, rotate_x, rotate_y, rotate_z


TOL = 1e-9


class TestTranslate:
    def test_translate_positive(self):
        p = translate(Point3D(1, 2, 3), Vector3D(1, 1, 1))
        assert abs(p.x - 2) < TOL and abs(p.y - 3) < TOL and abs(p.z - 4) < TOL

    def test_translate_zero(self):
        p = Point3D(5, 5, 5)
        result = translate(p, Vector3D(0, 0, 0))
        assert result == p

    def test_translate_negative(self):
        p = translate(Point3D(0, 0, 0), Vector3D(-3, -4, -5))
        assert abs(p.x + 3) < TOL


class TestScale:
    def test_uniform_scale(self):
        p = scale(Point3D(2, 2, 2), 3, 3, 3)
        assert abs(p.x - 6) < TOL

    def test_scale_from_origin(self):
        p = scale(Point3D(1, 1, 1), 2, 2, 2, origin=Point3D(1, 1, 1))
        assert p == Point3D(1, 1, 1)  # scaling from self = no movement

    @pytest.mark.parametrize("sx,sy,sz", [
        (1, 1, 1),
        (0.5, 2, 1),
        (10, 0.1, 5),
    ])
    def test_scale_roundtrip(self, sx, sy, sz):
        p = Point3D(3, 4, 5)
        scaled = scale(p, sx, sy, sz)
        back = scale(scaled, 1/sx, 1/sy, 1/sz)
        assert back == p


class TestRotations:
    def test_rotate_x_90(self):
        p = rotate_x(Point3D(0, 1, 0), math.pi / 2)
        assert abs(p.x - 0) < 1e-9
        assert abs(p.y - 0) < 1e-9
        assert abs(p.z - 1) < 1e-9

    def test_rotate_y_90(self):
        p = rotate_y(Point3D(1, 0, 0), math.pi / 2)
        assert abs(p.x - 0) < 1e-9
        assert abs(p.z + 1) < 1e-9

    def test_rotate_z_90(self):
        p = rotate_z(Point3D(1, 0, 0), math.pi / 2)
        assert abs(p.x - 0) < 1e-9
        assert abs(p.y - 1) < 1e-9

    def test_rotate_360_identity(self):
        p = Point3D(3, 4, 5)
        result = rotate_z(p, 2 * math.pi)
        assert abs(result.x - p.x) < 1e-9
        assert abs(result.y - p.y) < 1e-9
