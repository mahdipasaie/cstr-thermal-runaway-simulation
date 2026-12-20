"""Run the six notebooks headlessly and compare their numerical solutions."""
import json
from pathlib import Path
import sys
from unittest.mock import patch

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parent


def run(name):
    path = ROOT / (name + ".ipynb")
    scope = {}
    for cell in json.loads(path.read_text(encoding="utf-8"))["cells"]:
        if cell["cell_type"] == "code":
            with patch.object(plt, "show"):
                exec(compile("".join(cell["source"]), str(path), "exec"), scope)
    plt.close("all")
    for key in ("C", "T"):
        values = scope[key]
        if not np.isfinite(values).all() or values.min() < 0:
            raise ValueError(f"{name}: invalid {key}")
    np.testing.assert_allclose(scope["t"][-1], 10)
    return scope


def main():
    euler = run("Cstr_1")
    study = run("Cstr_2")
    implicit = run("Cstr_Implicit")
    dae = run("DAE_1")
    rk4 = run("Cstr_RK4")
    adaptive = run("Cstr_RK45")
    for key in ("C", "T"):
        np.testing.assert_allclose(implicit[key], dae[key], rtol=0, atol=1e-6)
    np.testing.assert_allclose(dae["error"], 0, atol=1e-10)

    fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), layout="constrained")
    grid = rk4["t"]
    for tc, color in [(303, "#006d77"), (305, "#be421d")]:
        ref = solve_ivp(lambda t, y: adaptive["derivatives"](y, tc),
                        (0, 10), adaptive["y0"], method="DOP853",
                        t_eval=grid, rtol=1e-11, atol=1e-13)
        if not ref.success:
            raise RuntimeError(ref.message)
        c, temp = ref.y
        peak = temp.argmax()
        print(f"{tc} K: peak {temp[peak]:.4f} K at {grid[peak]:.3f} min, "
              f"final {temp[-1]:.4f} K, {c[-1]:.6f} mol/L")
        if tc == 305:
            np.testing.assert_allclose(rk4["T"], temp, atol=0.05, rtol=0)
            np.testing.assert_allclose(adaptive["T"][-1], temp[-1], atol=0.05)
            errors = [abs(study["solve_euler"](h, tc)[2].max() - temp.max())
                      for h in (0.001, 0.0001)]
            if errors[1] >= errors[0]:
                raise AssertionError("Euler peak did not improve with refinement")
        else:
            for result in (euler, implicit):
                np.testing.assert_allclose(result["T"][-1], temp[-1], atol=0.1)
        for ax, values in zip(axes, (temp, c)):
            ax.plot(grid, values, lw=2, color=color, label=f"{tc} K coolant")

    for ax, title in zip(axes, ("Reactor temperature (K)", "Reactant A (mol/L)")):
        ax.set_title(title, loc="left", weight="bold")
        ax.set_xlabel("Time (min)")
        ax.set_xlim(0, 10)
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", alpha=0.2)
    axes[0].legend(frameon=False)
    if "--plot" in sys.argv:
        fig.savefig(ROOT / "cooling.png", dpi=180)
    print("All checks passed.")


if __name__ == "__main__":
    main()
