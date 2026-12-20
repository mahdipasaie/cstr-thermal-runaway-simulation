# Exothermic CSTR

$$
r = k_0 e^{-E_a/(RT)} C_A
$$

$$
\frac{dC_A}{dt} = \frac{F}{V}(C_{A,in}-C_A)-r
$$

$$
\frac{dT}{dt} = \frac{F}{V}(T_{in}-T) + \frac{-\Delta H}{\rho C_p}r - \frac{UA}{\rho V C_p}(T-T_c)
$$

## Parameters

| Quantity | Value |
|---|---|
| Reactor volume and flow | $V = 100$ L, $F = 100$ L/min |
| Feed | $C_{A,in} = 1$ mol/L, $T_{in} = 350$ K |
| Initial state | $C_A(0) \approx 0.877253$ mol/L, $T(0) \approx 324.4754$ K |
| Density and heat capacity | $\rho = 1000$ g/L, $C_p = 0.239$ J/(g·K) |
| Kinetics | $k_0 = 7.2 \times 10^{10}$ min⁻¹, $E_a/R = 8750$ K |
| Reaction enthalpy | $\Delta H = -50{,}000$ J/mol |
| Cooling | $UA = 50{,}000$ J/(min·K), $T_c = 303$ or $305$ K |
| Duration | 10 min |

## Assumptions

- Perfect mixing gives uniform temperature and concentration.
- A single irreversible, first-order reaction $A \rightarrow B$ releases heat.
- Volume, flow, feed conditions, fluid properties, $UA$ and coolant temperature remain constant during each run.
