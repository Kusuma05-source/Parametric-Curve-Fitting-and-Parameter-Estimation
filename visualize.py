import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from model import curve_xy


def plot_fit(t, x, y, theta, M, X, save_path):
    t_dense = np.linspace(t.min(), t.max(), 2000)
    xp, yp = curve_xy(t_dense, theta, M, X)

    plt.figure(figsize=(7, 7))
    plt.scatter(x, y, s=14, color="tab:red", label="given data", zorder=3)
    plt.plot(xp, yp, color="tab:blue", linewidth=1.5, label="fitted curve", zorder=2)
    plt.axis("equal")
    plt.legend()
    plt.title("Parametric curve fit")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.close()
