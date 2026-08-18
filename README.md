# Parametric Curve Fit — theta, M, X estimation

Estimates the unknowns `theta`, `M`, `X` in:

```
x(t) = t*cos(theta) - e^(M|t|) * sin(0.3t) * sin(theta) + X
y(t) = 42 + t*sin(theta) + e^(M|t|) * sin(0.3t) * cos(theta)
```

subject to:
- `0 deg < theta < 50 deg`
- `-0.05 < M < 0.05`
- `0 < X < 100`
- `6 < t < 60`

## How the fit works (`fit.py`)

The key trick: define `u = t`, `v = e^(M|t|) * sin(0.3t)`. Then

```
x - X = u*cos(theta) - v*sin(theta)
y - 42 = u*sin(theta) + v*cos(theta)
```

i.e. `(x - X, y - 42)` is just `(u, v)` rotated by `theta`. Two consequences:

1. **Rotation preserves length**, so `(x-X)^2 + (y-42)^2 = u^2 + v^2`. This
   equation only involves `M` and `X` (theta cancels out) — a small 2-param
   least-squares problem gives a good `M0, X0` guess.
2. Once `M0, X0` are known, `theta` is just the angle between the data
   vector `(x-X, y-42)` and `(u, v)`. Averaging that angle (circular mean)
   over all points gives `theta0`.

`(theta0, M0, X0)` is then used as the starting point for a bounded
nonlinear least-squares fit (`scipy.optimize.least_squares`) directly on
the raw `x, y` residuals, which cleans up any remaining error.

## Files

- `model.py` — the curve equations.
- `fit.py` — data loading + the two-stage fitting procedure above.
- `visualize.py` — plots data points vs. the fitted curve.
- `main.py` — runs everything end-to-end, prints `theta, M, X`, saves
  `outputs/results.json` and `outputs/fit_plot.png`.
- `data/xy_data.csv` — **empty placeholder**. Replace with the real data.

## Data format

`data/xy_data.csv` needs a header row and columns `t, x, y` (any order,
case-insensitive):

```
t,x,y
6.0,12.34,50.1
6.5,12.90,50.4
...
```

If the assignment's `xy_data.csv` only has `x, y` (no `t` column), open an
issue for yourself: you'll need to either recover `t` (e.g. it's likely
sampled at even steps across `6 < t < 60` in file order) or extend
`fit.py` to jointly optimize per-point `t` values alongside `theta, M, X`.

## Usage

```bash
pip install -r requirements.txt
python main.py
```

Output includes the numeric values and a Desmos-style LaTeX string in the
exact format the assignment's example uses, e.g.:

```
\left(t*\cos(0.4123)-e^{0.0231\left|t\right|}\cdot\sin(0.3t)\sin(0.4123)+45.2000,42+t*\sin(0.4123)+e^{0.0231\left|t\right|}\cdot\sin(0.3t)\cos(0.4123)\right)
```

Paste that into Desmos to sanity-check visually, alongside checking
`outputs/fit_plot.png` locally.
