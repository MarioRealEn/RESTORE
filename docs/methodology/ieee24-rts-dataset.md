# IEEE 24-bus Reliability Test System dataset

## Scope

This repository uses the **single-area IEEE 24-bus Reliability Test System**, not the three-area 73-bus RTS-96 model and not the modern RTS-GMLC dataset.

Two complementary, unchanged source files are combined:

1. `ieeerts79.txt` from the University of Washington Power Systems Test Case Archive. It contains the original RTS-79 load model and aggregate generating-unit reliability data.
2. `case24_ieee_rts.m` from MATPOWER 8.1. It contains a MATPOWER version 2 static power-flow and optimal-power-flow case for the 24-bus network.

These are two representations of the same IEEE Reliability Test System, not an
unrelated IEEE network and load dataset. MATPOWER identifies
`case24_ieee_rts.m` as power-flow data for the IEEE Reliability Test System and
the case header cites the original 1979 RTS publication and its 1996 update.
RESTORE uses the MATPOWER representation for network and peak operating data,
and the original RTS-79 archive for chronological load multipliers and
generating-unit reliability statistics.

| RESTORE input | Upstream representation | Role in RESTORE |
|---|---|---|
| `ieeerts79.txt` | University of Washington archive of the original RTS-79 tables | Annual peak, chronological load multipliers, and unit-class reliability |
| `case24_ieee_rts.m` | MATPOWER 8.1 representation of the IEEE RTS | Buses, peak nodal demand, generators, branches, operating limits, and supplemental costs |
| `hourly_load_profile` | Derived by RESTORE | Deterministic combination of the RTS-79 annual peak and percentage tables |
| Nodal load profiles | Derived by RESTORE | MATPOWER peak nodal demands scaled by the common RTS-79 system multiplier |

The raw files are stored locally in `data/external/ieee24-rts/`. The directory is intentionally ignored by Git. Reproduce it with:

```powershell
uv run python scripts/download_ieee24_rts.py
```

The downloader verifies these SHA-256 checksums:

| File | SHA-256 |
|---|---|
| `ieeerts79.txt` | `b732bc2720526a6e9b14f95ecff078cc946adf5654bc3576a099f89efd6e1ddc` |
| `case24_ieee_rts.m` | `a383a9001fd03ab54b2bc590364a71119fd07e82ab814adfd824ce08f9eb26ce` |

The Python loader exposes the following normalized tables. The reconstructed
profile is computed on demand and is also included by `export_csv()`.

| Python attribute / CSV | Rows | Columns | Contents |
|---|---:|---:|---|
| `buses` | 24 | 14 | Bus type, demand, shunts, voltage state and limits, nominal voltage, area and zone |
| `generators` | 33 | 24 | Operating point, active/reactive limits, voltage target, ramp fields, unit code and fuel |
| `branches` | 38 | 17 | Circuit endpoints, impedance, charging, ratings, tap/shift, status and derived equipment type |
| `generator_costs` | 33 | 10 | Polynomial cost coefficients and generator/bus keys |
| `weekly_peak_load` | 52 | 2 | Weekly peak as a percentage of annual peak |
| `daily_peak_load` | 7 | 2 | Daily peak as a percentage of weekly peak |
| `hourly_peak_load` | 24 | 8 | Six seasonal/day-type hourly multiplier series |
| `generation_reliability` | 9 | 7 | Unit-class capacity, count, MTTF, MTTR and derived outage rate |
| `hourly_load_profile` | 8,736 | 11 | Reconstructed hour, calendar-template labels, component multipliers and MW load |

## Dataset contents

### Static network and operating case

The MATPOWER file contains:

- **24 buses** at nominal voltage levels of 138 kV and 230 kV.
- **17 buses with non-zero demand** and a total peak active demand of 2,850 MW.
- **33 generator rows**: 32 generating units plus one synchronous condenser.
- **3,405 MW** of installed active-power capacity.
- **38 branch circuits**, including five transformers. Parallel circuits are retained as separate rows.
- **33 quadratic generator-cost rows**, one corresponding to each generator row.
- A system base of **100 MVA**.

#### `buses`

Important columns include bus identifier and type, active and reactive demand, shunt conductance and susceptance, area, voltage magnitude and angle, nominal voltage, zone, and voltage limits. MATPOWER bus types are normalized to `PQ`, `PV`, `reference`, or `isolated`; bus 13 is the reference bus.

#### `generators`

Each row describes one unit or synchronous condenser: its bus, active/reactive operating point, reactive limits, voltage target, status, active-power limits, capability-curve fields, ramp fields, and participation factor. `unit_code` and a derived `fuel_type` are included for exploration.

The `Pg` values are case operating-point inputs, not an independently verified dispatch result. No power-flow or optimal-power-flow calculation is performed by the loader.

#### `branches`

Each row describes one circuit: endpoint buses, series resistance/reactance, charging susceptance, three ratings, transformer tap ratio and phase shift, status, and angle limits. A zero tap ratio is MATPOWER's convention for a normal line; a non-zero ratio identifies a transformer here.

The source does not distinguish ordinary lines from cables, so visualizations group both as `line` and distinguish only transformers.

#### `generator_costs`

All rows use MATPOWER's polynomial-cost model with quadratic, linear, and constant coefficients. The file does not identify a currency basis, so plots and analyses should not attach a currency symbol without additional provenance.

### Load model

The RTS-79 archive provides:

- Annual peak load: **2,850 MW**.
- 52 weekly peak percentages.
- Seven daily peak percentages relative to the weekly peak.
- 24 hourly percentages for each of six combinations: winter/summer/spring-fall and weekday/weekend.

`build_hourly_load_profile()` combines these multipliers into an **8,736-hour** template: 52 weeks × 7 days × 24 hours. This is a 364-day synthetic profile, not a dated calendar year. It does not include leap days, holidays, weather, or forecast errors. The implementation lives in the simulator-facing `restore.simulation.load_profiles` module; the data-object method is a convenience wrapper.

`build_nodal_load_profiles()` derives an unaggregated hourly series for each
requested bus by applying the same system multiplier to its MATPOWER peak
demand:

```text
active_load(bus, hour) = bus_peak_active_load × system_load(hour) / 2,850 MW
reactive_load(bus, hour) = bus_peak_reactive_load × system_load(hour) / 2,850 MW
```

Consequently, the sum of all active nodal series equals the RTS-79 system load
at every hour, and each bus reaches its MATPOWER demand at the annual peak.
This is a proportional synthetic allocation: all buses share one temporal
shape. The source does not contain measured bus histories, bus-specific weather
effects, or chronological generator dispatch.

These profiles are intentionally unconstrained demand inputs. They do not
enforce Kirchhoff's laws, power balance, voltage or branch limits, dispatch, or
restoration decisions. See
[`synthetic-load-profiles.md`](synthetic-load-profiles.md) for the intended
boundary between profile generation and the future simulator.

### Generating-unit reliability

The original archive contains nine unit classes covering 32 generating units. Each class specifies:

- Fuel type.
- Capacity of each unit.
- Number of units.
- Mean time to failure (MTTF), in hours.
- Mean time to repair (MTTR), in hours.

The loader derives total class capacity and the forced-outage rate `MTTR / (MTTF + MTTR)`. The source supplies class-level statistics, not an outage chronology for individual units.

## Python usage

```python
from restore.data import load_ieee24_rts

rts = load_ieee24_rts()
print(rts.summary())

rts.buses.head()
rts.generators.groupby("fuel_type")["pmax_mw"].sum()
rts.branches.sort_values("rate_a_mva")

hourly = rts.build_hourly_load_profile()
hourly.plot(x="profile_hour", y="total_load_mw")

nodal = rts.build_nodal_load_profiles([3, 15, 18])
nodal.query("week == 1").pivot(
    index="profile_hour", columns="bus_id", values="active_load_mw"
).plot()
```

Export normalized CSV tables:

```python
rts.export_csv("outputs/ieee24-rts/tables")
```

## Visualizations

```python
from restore.visualization import (
    plot_branch_ratings,
    plot_bus_loads,
    plot_generation_capacity,
    plot_generation_reliability,
    plot_load_profiles,
    plot_network,
    plot_static_overview,
)

plot_network(rts, layout="spring", node_metric="load_mw")
plot_network(rts, layout="voltage", node_metric="generation_capacity_mw")
plot_bus_loads(rts)
plot_generation_capacity(rts)
plot_branch_ratings(rts)
plot_load_profiles(rts)
plot_generation_reliability(rts)
plot_static_overview(rts)
```

Available network layouts are `spring`, `circular`, `area`, and `voltage`. They are algorithmic schematic layouts. The dataset contains no geographic coordinates, so node positions must not be interpreted as real locations or distances.

Generate a standard figure set from the command line:

```powershell
uv run python scripts/explore_ieee24_rts.py
```

Add `--show` for interactive windows, `--layout voltage` to change the topology layout, or `--export-csv` to write normalized tables. Generated files go to the ignored `outputs/ieee24-rts/` directory.

### Interactive dashboard

The local dashboard is the easiest way to decide which figures are useful
before generating publication files:

```powershell
.\scripts\start_ieee24_dashboard.ps1
```

Open <http://localhost:3000>. The plot library contains eight selectable views:

- Network topology, with four schematic layouts and four node-color metrics.
- Active and reactive bus demand, optionally restricted to load buses.
- Installed generation capacity, filterable by fuel type.
- Individual branch thermal ratings, filterable by equipment type.
- Weekly, daily, and seasonal hourly load multipliers.
- Unaggregated nodal active/reactive load histories, with bus selection,
  week/full-year ranges, hover values, and CSV export.
- Annual or seasonal load-duration curves.
- Generating-unit capacity and forced-outage-rate classes.

The dashboard displays hover values and applies plot filters immediately.
**Generate selected PNGs** downloads the currently visible state of every
selected plot at two-times screen resolution. The generated browser data under
`dashboard/public/data/` are derived from the local source files and are
intentionally ignored by Git; the launcher rebuilds them on every start.

The dashboard does not solve a power flow and does not add geographic
information. Its topology positions remain algorithmic schematics. It also does
not infer bus-specific temporal diversity or generator dispatch; the nodal load
view uses the proportional RTS-79 derivation documented above.

## Limitations

This local combination does not contain:

- The full 73-bus, three-area RTS-96 model.
- RTS-GMLC renewable profiles or geographic coordinates.
- Dynamic generator models, protection settings, or transient-stability data.
- Solved branch power flows or contingency results.
- Individual chronological failure and repair events.
- Real measurements from an operating grid.

The test system is synthetic. It is suitable for reproducible methodological work but must not be represented as a real transmission network.

## Sources and citations

- Probability Methods Subcommittee, “IEEE Reliability Test System,” *IEEE Transactions on Power Apparatus and Systems*, vol. PAS-98, no. 6, pp. 2047–2054, 1979. [DOI 10.1109/TPAS.1979.319398](https://doi.org/10.1109/TPAS.1979.319398).
- C. Grigg et al., “The IEEE Reliability Test System-1996,” *IEEE Transactions on Power Systems*, vol. 14, no. 3, pp. 1010–1020, 1999. [IEEE Xplore](https://ieeexplore.ieee.org/document/780914).
- [University of Washington Power Systems Test Case Archive: RTS](https://labs.ece.uw.edu/pstca/rts/pg_tcarts.htm).
- R. D. Zimmerman and C. E. Murillo-Sánchez, *MATPOWER*, version 8.1, 2025. [DOI 10.5281/zenodo.15871662](https://doi.org/10.5281/zenodo.15871662).
- R. D. Zimmerman, C. E. Murillo-Sánchez, and R. J. Thomas, “MATPOWER: Steady-State Operations, Planning, and Analysis Tools for Power Systems Research and Education,” *IEEE Transactions on Power Systems*, vol. 26, no. 1, pp. 12–19, 2011. [DOI 10.1109/TPWRS.2010.2051168](https://doi.org/10.1109/TPWRS.2010.2051168).
- [MATPOWER `case24_ieee_rts` documentation](https://matpower.org/docs/ref/matpower4.1/case24_ieee_rts.html).

MATPOWER's software is distributed under the BSD 3-clause license, but its license file explicitly states that MATPOWER case files are not covered by that software license. Preserve the case-file attribution and cite the underlying IEEE RTS publications when using these data.
