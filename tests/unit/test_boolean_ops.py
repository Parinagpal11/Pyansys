"""Unit tests for boolean geometry operations."""
import pytest
from src.geometry.primitives import Box, Point3D
from src.geometry.boolean_ops import intersection, union_bounding_box, volume_difference


class TestIntersection:
    def test_overlapping_boxes(self):
        a = Box(Point3D(0, 0, 0), 4, 4, 4)
        b = Box(Point3D(2, 2, 2), 4, 4, 4)
        result = intersection(a, b)
        assert result is not None
        assert abs(result.volume() - 8.0) < 1e-9

    def test_non_overlapping_boxes(self):
        a = Box(Point3D(0, 0, 0), 2, 2, 2)
        b = Box(Point3D(5, 5, 5), 2, 2, 2)
        assert intersection(a, b) is None

    def test_touching_boxes_no_volume(self):
        a = Box(Point3D(0, 0, 0), 2, 2, 2)
        b = Box(Point3D(2, 0, 0), 2, 2, 2)
        # Just touching, no interior overlap
        result = intersection(a, b)
        assert result is None or result.volume() == 0.0

    def test_contained_box(self):
        outer = Box(Point3D(0, 0, 0), 10, 10, 10)
        inner = Box(Point3D(2, 2, 2), 2, 2, 2)
        result = intersection(outer, inner)
        assert result is not None
        assert abs(result.volume() - inner.volume()) < 1e-9


class TestUnion:
    def test_union_two_unit_boxes(self):
        a = Box(Point3D(0, 0, 0), 1, 1, 1)
        b = Box(Point3D(1, 0, 0), 1, 1, 1)
        u = union_bounding_box(a, b)
        assert abs(u.width - 2) < 1e-9
        assert abs(u.volume() - 2.0) < 1e-9

    def test_union_identical_boxes(self):
        a = Box(Point3D(0, 0, 0), 3, 3, 3)
        u = union_bounding_box(a, a)
        assert abs(u.volume() - a.volume()) < 1e-9


class TestVolumeDifference:
    def test_no_overlap(self):
        a = Box(Point3D(0, 0, 0), 2, 2, 2)
        b = Box(Point3D(10, 10, 10), 1, 1, 1)
        assert abs(volume_difference(a, b) - a.volume()) < 1e-9

    def test_full_overlap(self):
        a = Box(Point3D(0, 0, 0), 3, 3, 3)
        result = volume_difference(a, a)
        assert abs(result) < 1e-9
