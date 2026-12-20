# Thermal runaway in an exothermic CSTR

How much can a 2 K change in coolant temperature matter? In this simulation of a continuous stirred-tank reactor (CSTR), raising the coolant from **303 K to 305 K** increases the peak reactor temperature by **143 K**. Six Python notebooks explore the transient and show how the choice of time step affects the prediction.

![At 305 K coolant temperature, the reactor spikes to 476 K near 2.52 minutes as reactant A is rapidly depleted. At 303 K, the temperature stays below 334 K.](cooling.png)

| Coolant | Peak temperature | Time of peak | Temperature at 10 min | Concentration at 10 min |
|---|---:|---:|---:|---:|
| 303 K | 333.21 K | 5.152 min | 332.60 K | 0.78626 mol/L |
| 305 K | 476.31 K | 2.521 min | 379.69 K | 0.10029 mol/L |

Both runs start at 324.47544 K and 0.877253 mol/L. The table and plot use SciPy’s DOP853 solver with relative tolerance 1e-11 and absolute tolerance 1e-13. Peaks are sampled every 0.001 min. Looking only at the final temperature would miss the largest excursion.

## Run locally

From the repository root with Python 3.10 on macOS or Linux, run

```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python verify.py
jupyter lab
```

Start with [the model and balances](Cstr_1.ipynb). Select the Python 3 kernel and run all cells in order. Each notebook is self-contained. Outputs are cleared in Git. Run `python verify.py --plot` to regenerate the figure.

## Explore the solvers

| Notebook | Coolant | What to look for |
|---|---:|---|
| [Forward Euler](Cstr_1.ipynb) | 303 K | How the mass and energy balances advance together |
| [Step-size study](Cstr_2.ipynb) | 305 K | Why coarse Euler steps produce nonphysical states |
| [Classical RK4](Cstr_RK4.ipynb) | 305 K | A fixed-step estimate of the peak |
| [Adaptive RK45](Cstr_RK45.ipynb) | 305 K | How the step size changes during rapid heating |
| [Backward Euler](Cstr_Implicit.ipynb) | 303 K | Newton iterations with a JAX Jacobian |
| [Differential-algebraic model](DAE_1.ipynb) | 303 K | Solving for reaction rate as a third unknown |

## Model and interpretation

The tank is perfectly mixed, with constant volume, density, heat capacity and coolant temperature. The irreversible reaction $A \rightarrow B$ releases heat. As the tank warms, the Arrhenius rate increases. In the hotter case, rapid consumption of A eventually limits heat generation and the temperature falls.

$$
r = k_0 e^{-E_a/(RT)} C_A
$$

$$
\frac{dC_A}{dt} = \frac{F}{V}(C_{A,in}-C_A)-r
$$

$$
\frac{dT}{dt} = \frac{F}{V}(T_{in}-T) + \frac{-\Delta H}{\rho C_p}r - \frac{UA}{\rho V C_p}(T-T_c)
$$

The feed enters at 350 K and 1 mol/L. The flow is 100 L/min through a 100 L tank. Each notebook lists the kinetic and thermal parameters with units.

## Numerical checks

At 305 K, forward Euler gives an invalid state at a step of 0.005 min. At 0.001 min it predicts a peak of 476.72 K, improving to 476.36 K at 0.0001 min. The spike persists under refinement.

[verify.py](verify.py) executes the notebook code, checks the RK4 temperature trajectory against DOP853, compares final temperatures, and checks Euler refinement. It also compares the backward Euler and differential-algebraic solutions and checks the reaction-rate constraint.

These checks measure numerical agreement within an idealized model. The two cases do not establish a safe operating limit or validate the model against plant data.
