import numpy as np
import pandas as pd
from scipy.optimize import least_squares, minimize_scalar

from model import curve_xy

THETA_MIN, THETA_MAX = 0.0, np.deg2rad(50.0)   # 0 < theta < 50 deg
M_MIN, M_MAX = -0.05, 0.05                     # -0.05 < M < 0.05
X_MIN, X_MAX = 0.0, 100.0                      # 0 < X < 100
T_MIN, T_MAX = 6.0, 60.0                       # 6 < t < 60
Y_OFFSET = 42.0


def load_data(csv_path):
   
    df = pd.read_csv(csv_path)
    df.columns = [c.strip().lower() for c in df.columns]

    missing = [c for c in ("x", "y") if c not in df.columns]
    if missing:
        raise ValueError(
            f"CSV is missing required column(s) {missing}. "
            f"Found columns: {list(df.columns)}."
        )

    df = df.dropna(subset=["x", "y"])
    return df["x"].to_numpy(dtype=float), df["y"].to_numpy(dtype=float)


def residuals(params, t, x, y):
    theta, M, X = params
    xp, yp = curve_xy(t, theta, M, X, Y_OFFSET)
    return np.concatenate([xp - x, yp - y])


def estimate_t_array(x, y, theta, M, X):
   
    t_out = np.empty(len(x))
    for i, (xi, yi) in enumerate(zip(x, y)):
        def dist2(t):
            xp, yp = curve_xy(t, theta, M, X, Y_OFFSET)
            return (xp - xi) ** 2 + (yp - yi) ** 2
        res = minimize_scalar(dist2, bounds=(T_MIN, T_MAX), method="bounded")
        t_out[i] = res.x
    return t_out


def fit_params(x, y, n_iter=8, verbose=True):
   
    n = len(x)
    t = np.linspace(T_MIN, T_MAX, n)
    theta, M, X = np.deg2rad(20.0), 0.0, 50.0  # rough center-of-range start
    result = None

    for i in range(n_iter):
        result = least_squares(
            residuals, x0=[theta, M, X], args=(t, x, y),
            bounds=([THETA_MIN, M_MIN, X_MIN], [THETA_MAX, M_MAX, X_MAX]),
        )
        theta, M, X = result.x
        t = estimate_t_array(x, y, theta, M, X)
        if verbose:
            print(f"  iter {i}: theta={np.degrees(theta):.3f}deg  M={M:.5f}  X={X:.3f}  cost={result.cost:.4f}")

    return float(theta), float(M), float(X), t, result


def to_desmos_latex(theta, M, X, y_offset=42.0):
    return (
        f"\\left(t*\\cos({theta:.4f})-e^{{{M:.4f}\\left|t\\right|}}"
        f"\\cdot\\sin(0.3t)\\sin({theta:.4f})+{X:.4f},"
        f"{y_offset:.4g}+t*\\sin({theta:.4f})+"
        f"e^{{{M:.4f}\\left|t\\right|}}\\cdot\\sin(0.3t)\\cos({theta:.4f})\\right)"
    )