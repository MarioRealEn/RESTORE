# Synthetic load profiles and the simulator boundary

## Purpose

`restore.simulation.load_profiles` owns the reusable code that constructs
synthetic demand trajectories. These profiles are scenario inputs for the
future RESTORE simulator; they are not simulator outputs and are not guaranteed
to be electrically feasible.

The current pipeline has two stages:

1. `build_rts79_system_load_profile()` combines the RTS-79 annual peak and its
   weekly, daily, and hourly percentage tables into an 8,736-hour system demand
   trajectory.
2. `allocate_proportional_nodal_load()` scales each node's active and reactive
   peak demand by the system-level multiplier.

The second stage deliberately gives every node the same temporal shape. This
preserves the aggregate active-load trajectory when node peaks sum to the
reference system peak, but it does not create spatial or behavioral diversity.

## What the module does not enforce

The generated trajectories do not enforce:

- Kirchhoff's current or voltage laws;
- AC or DC power-flow equations;
- active/reactive power balance or network losses;
- voltage, branch thermal, generator, reserve, or ramp limits;
- commitment, dispatch, protection, restoration, or control decisions.

A future simulator should treat demand trajectories as exogenous scenario data,
combine them with network state and control decisions, and use a power-flow or
optimization solver to compute feasible states. Keeping this boundary explicit
allows the demand generator to remain useful when richer stochastic, weather,
sector, or bus-specific models replace the proportional allocation.

## Python API

Use the simulator-facing functions when constructing scenarios independently of
the IEEE data wrapper:

```python
from restore.data import load_ieee24_rts
from restore.simulation import (
    allocate_proportional_nodal_load,
    build_rts79_system_load_profile,
)

rts = load_ieee24_rts()

system_demand = build_rts79_system_load_profile(
    rts.annual_peak_load_mw,
    rts.weekly_peak_load,
    rts.daily_peak_load,
    rts.hourly_peak_load,
)

nodal_demand = allocate_proportional_nodal_load(
    system_demand,
    rts.buses[["bus_id", "pd_mw", "qd_mvar"]],
    reference_system_peak_mw=rts.annual_peak_load_mw,
)
```

For exploratory work, `rts.build_hourly_load_profile()` and
`rts.build_nodal_load_profiles()` remain convenience wrappers around these
functions.

Both generated data frames carry metadata in `DataFrame.attrs` marking them as
synthetic and recording that network constraints have not been applied. Persist
the same distinction explicitly in scenario configuration and experiment
metadata because not every tabular file format preserves pandas attributes.
