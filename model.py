"""
Parametric curve model.

    x(t) = t*cos(theta) - e^(M*|t|) * sin(0.3t) * sin(theta) + X
    y(t) = 42 + t*sin(theta) + e^(M*|t|) * sin(0.3t) * cos(theta)

Key structural observation (used by fit.py for a smart initial guess):

    (x - X, y - 42) = R(theta) . (u, v)

where R(theta) is the standard 2D rotation matrix and

    u = t
    v = e^(M*|t|) * sin(0.3t)

i.e. the curve is just the "un-rotated" curve (t, e^(M|t|)sin(0.3t))
rotated by theta and translated by (X, 42).
"""

import numpy as np


def uv(t, M):
    """Un-rotated point (u, v) = (t, e^(M|t|) * sin(0.3t))."""
    t = np.asarray(t, dtype=float)
    u = t
    v = np.exp(M * np.abs(t)) * np.sin(0.3 * t)
    return u, v


def curve_xy(t, theta, M, X, y_offset=42.0):
    """
    Evaluate the curve at parameter value(s) t.
    theta must be in RADIANS.
    """
    u, v = uv(t, M)
    x = u * np.cos(theta) - v * np.sin(theta) + X
    y = y_offset + u * np.sin(theta) + v * np.cos(theta)
    return x, y
