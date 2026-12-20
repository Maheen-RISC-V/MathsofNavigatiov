"""Calculus-based 2D navigation model for an illustrative short route."""
from __future__ import annotations
import math
from typing import Callable
import numpy as np


def velocity_components(speed_knots: float, heading_deg: float) -> tuple[float, float]:
    """Return (east, north) velocity in NM/hour.

    Heading is clockwise from north: 0° north, 90° east, 180° south.
    """
    theta = math.radians(heading_deg)
    return speed_knots * math.sin(theta), speed_knots * math.cos(theta)


def heading_function(t: float) -> float:
    """Illustrative smooth heading profile, in degrees, for t in hours."""
    return 35.0 + 20.0 * math.sin(math.pi * t / 6.0)


def speed_function(t: float) -> float:
    """Illustrative speed profile in knots (NM/hour)."""
    return 12.0 + 1.5 * math.cos(math.pi * t / 6.0)


def trapezoidal_integral(y: np.ndarray, x: np.ndarray) -> float:
    """Composite trapezoidal approximation of integral y dx."""
    return float(np.trapezoid(y, x))


def simulate_route(
    heading: Callable[[float], float] = heading_function,
    speed: Callable[[float], float] = speed_function,
    duration_hours: float = 6.0,
    steps: int = 1201,
) -> dict[str, np.ndarray | float]:
    """Integrate velocity to obtain position and integrate speed for distance."""
    if duration_hours <= 0:
        raise ValueError("duration_hours must be positive")
    if steps < 2:
        raise ValueError("steps must be at least 2")

    t = np.linspace(0.0, duration_hours, steps)
    headings = np.array([heading(float(ti)) for ti in t], dtype=float)
    speeds = np.array([speed(float(ti)) for ti in t], dtype=float)

    if np.any(speeds < 0):
        raise ValueError("speed cannot be negative")

    theta = np.deg2rad(headings)
    vx = speeds * np.sin(theta)  # eastward component
    vy = speeds * np.cos(theta)  # northward component

    # Cumulative trapezoidal integration, implemented without SciPy.
    dt = np.diff(t)
    x = np.zeros_like(t)
    y = np.zeros_like(t)
    x[1:] = np.cumsum(0.5 * (vx[:-1] + vx[1:]) * dt)
    y[1:] = np.cumsum(0.5 * (vy[:-1] + vy[1:]) * dt)

    distance = trapezoidal_integral(speeds, t)
    displacement = math.hypot(float(x[-1]), float(y[-1]))
    return {
        "time": t, "heading": headings, "speed": speeds,
        "vx": vx, "vy": vy, "x": x, "y": y,
        "distance_nm": distance,
        "east_displacement_nm": float(x[-1]),
        "north_displacement_nm": float(y[-1]),
        "displacement_nm": displacement,
        "average_speed_knots": distance / duration_hours,
    }


def circular_route(radius_nm: float, angular_speed_rad_per_hour: float,
                   t: np.ndarray) -> tuple[np.ndarray, np.ndarray, float]:
    """Exact circular parametric path and its arc length over supplied times."""
    if radius_nm <= 0:
        raise ValueError("radius must be positive")
    x = radius_nm * np.cos(angular_speed_rad_per_hour * t)
    y = radius_nm * np.sin(angular_speed_rad_per_hour * t)
    arc_length = radius_nm * abs(angular_speed_rad_per_hour) * float(t[-1] - t[0])
    return x, y, arc_length


def taylor_sin(x: float, terms: int = 5) -> float:
    """Maclaurin approximation of sin(x), with x in radians."""
    if terms < 1:
        raise ValueError("terms must be at least 1")
    total = 0.0
    for n in range(terms):
        total += ((-1) ** n) * (x ** (2 * n + 1)) / math.factorial(2 * n + 1)
    return total
