import json
import os

import numpy as np

from fit import load_data, fit_params, to_desmos_latex
from visualize import plot_fit

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "xy_data.csv")
OUT_DIR = os.path.join(BASE_DIR, "outputs")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    x, y = load_data(DATA_PATH)
    if len(x) == 0:
        raise SystemExit(
            f"No data found in {DATA_PATH}. "
            "Paste your real x,y rows into that CSV (see README) and rerun."
        )

    theta, M, X, t, result = fit_params(x, y)
    theta_deg = np.degrees(theta)

    print("=== Fitted parameters ===")
    print(f"theta = {theta:.6f} rad  ({theta_deg:.4f} deg)")
    print(f"M     = {M:.6f}")
    print(f"X     = {X:.6f}")
    print(f"final least_squares cost: {result.cost:.6e}")

    latex = to_desmos_latex(theta, M, X)
    print("\nDesmos-style LaTeX (paste into Desmos or the README):")
    print(latex)

    with open(os.path.join(OUT_DIR, "results.json"), "w") as f:
        json.dump(
            {
                "theta_rad": theta,
                "theta_deg": theta_deg,
                "M": M,
                "X": X,
                "latex": latex,
            },
            f,
            indent=2,
        )

    plot_fit(t, x, y, theta, M, X, os.path.join(OUT_DIR, "fit_plot.png"))
    print(f"\nSaved results.json and fit_plot.png to {OUT_DIR}/")


if __name__ == "__main__":
    main()