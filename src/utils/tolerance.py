"""Floating-point comparison helpers for geometry assertions."""

DEFAULT_TOL = 1e-6


def approx_equal(a: float, b: float, tol: float = DEFAULT_TOL) -> bool:
    return abs(a - b) <= tol


def assert_approx(a: float, b: float, tol: float = DEFAULT_TOL,
                  label: str = "") -> None:
    if not approx_equal(a, b, tol):
        msg = f"{'[' + label + '] ' if label else ''}Expected {b}, got {a} (tol={tol})"
        raise AssertionError(msg)
