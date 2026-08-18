Parametric Curve Fitting and Parameter Estimation
This project estimates unknown parameters θ, M, and X of a parametric curve using nonlinear least‑squares optimization. It provides a complete workflow from data loading to visualization and result storage.

Features:
Load curve data from CSV files
Estimate parameters within defined bounds
Minimize fitting error using SciPy’s least‑squares solver
Generate fitted curve with NumPy
Visualize results with Matplotlib
Save outputs (parameters, cost, plots) in results.json

Technologies:
Python
NumPy
Pandas
SciPy
Matplotlib

Output:
Estimated values of θ, M, and X
Least‑squares fitting cost
Curve visualization comparing fitted vs. observed data
Results stored in results.json
