"""Build synthetic demand inputs for simulation scenarios.

The functions in this module create demand trajectories only. They do not solve
an AC or DC power flow, enforce Kirchhoff's laws, dispatch generators, or apply
voltage, thermal, ramping, reserve, or restoration constraints. A future
simulator can use these trajectories as exogenous demand inputs and then turn
them into feasible network states through its model and solver.
"""

from __future__ import annotations

import math

import pandas as pd

_DAY_NAMES = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
)

_HOURLY_PERCENT_COLUMNS = tuple(
    f"{season}_{day_type}_percent"
    for season in ("winter", "summer", "spring_fall")
    for day_type in ("weekday", "weekend")
)


def _require_columns(table: pd.DataFrame, required: set[str], table_name: str) -> None:
    missing = sorted(required - set(table.columns))
    if missing:
        raise ValueError(f"{table_name} is missing required columns: {missing}")


def _require_finite_nonnegative(
    table: pd.DataFrame, columns: tuple[str, ...], table_name: str
) -> None:
    values = table.loc[:, list(columns)].apply(pd.to_numeric, errors="coerce")
    if values.isna().any().any() or not values.map(math.isfinite).all().all():
        raise ValueError(f"{table_name} contains non-numeric or non-finite values.")
    if (values < 0).any().any():
        raise ValueError(f"{table_name} percentages must be non-negative.")


def build_rts79_system_load_profile(
    annual_peak_load_mw: float,
    weekly_peak_load: pd.DataFrame,
    daily_peak_load: pd.DataFrame,
    hourly_peak_load: pd.DataFrame,
) -> pd.DataFrame:
    """Build the synthetic 8,736-hour RTS-79 system demand trajectory.

    The three RTS-79 percentage tables are multiplied by the annual system
    peak. The result is a reusable scenario input, not a solved network state.
    """

    if not math.isfinite(annual_peak_load_mw) or annual_peak_load_mw <= 0:
        raise ValueError("annual_peak_load_mw must be finite and positive.")

    _require_columns(weekly_peak_load, {"week", "percent"}, "weekly_peak_load")
    _require_columns(daily_peak_load, {"day_name", "percent"}, "daily_peak_load")
    _require_columns(
        hourly_peak_load,
        {"hour", *_HOURLY_PERCENT_COLUMNS},
        "hourly_peak_load",
    )

    if weekly_peak_load["week"].astype(int).tolist() != list(range(1, 53)):
        raise ValueError("weekly_peak_load must contain ordered weeks 1 through 52.")
    if tuple(daily_peak_load["day_name"]) != _DAY_NAMES:
        raise ValueError("daily_peak_load must contain Monday through Sunday in order.")
    if hourly_peak_load["hour"].astype(int).tolist() != list(range(24)):
        raise ValueError("hourly_peak_load must contain ordered hours 0 through 23.")

    _require_finite_nonnegative(weekly_peak_load, ("percent",), "weekly_peak_load")
    _require_finite_nonnegative(daily_peak_load, ("percent",), "daily_peak_load")
    _require_finite_nonnegative(
        hourly_peak_load,
        _HOURLY_PERCENT_COLUMNS,
        "hourly_peak_load",
    )

    daily_lookup = daily_peak_load.set_index("day_name")["percent"]
    hourly_lookup = hourly_peak_load.set_index("hour")
    records: list[dict[str, object]] = []

    for week_row in weekly_peak_load.itertuples(index=False):
        week = int(week_row.week)
        if week <= 8 or week >= 44:
            season = "winter"
        elif 18 <= week <= 30:
            season = "summer"
        else:
            season = "spring_fall"

        for day_index, day_name in enumerate(_DAY_NAMES):
            day_type = "weekend" if day_name in {"Saturday", "Sunday"} else "weekday"
            daily_percent = float(daily_lookup.loc[day_name])
            hourly_column = f"{season}_{day_type}_percent"

            for hour in range(24):
                hourly_percent = float(hourly_lookup.loc[hour, hourly_column])
                load_mw = (
                    annual_peak_load_mw
                    * float(week_row.percent)
                    / 100
                    * daily_percent
                    / 100
                    * hourly_percent
                    / 100
                )
                records.append(
                    {
                        "profile_hour": len(records),
                        "week": week,
                        "day_index": day_index,
                        "day_name": day_name,
                        "hour": hour,
                        "season": season,
                        "day_type": day_type,
                        "weekly_percent": float(week_row.percent),
                        "daily_percent": daily_percent,
                        "hourly_percent": hourly_percent,
                        "total_load_mw": load_mw,
                    }
                )

    profile = pd.DataFrame.from_records(records)
    profile.attrs.update(
        {
            "synthetic": True,
            "network_constraints_applied": False,
            "profile_method": "rts79_system_load_template",
        }
    )
    return profile


def allocate_proportional_nodal_load(
    system_profile: pd.DataFrame,
    nodal_peak_demands: pd.DataFrame,
    *,
    reference_system_peak_mw: float,
    node_id_column: str = "bus_id",
    active_peak_column: str = "pd_mw",
    reactive_peak_column: str = "qd_mvar",
) -> pd.DataFrame:
    """Apply one system load shape proportionally to a set of node peaks.

    Every node receives the same temporal multiplier. This preserves the total
    active system trajectory when the node peaks sum to the reference peak, but
    it does not model nodal diversity or electrical feasibility.
    """

    if not math.isfinite(reference_system_peak_mw) or reference_system_peak_mw <= 0:
        raise ValueError("reference_system_peak_mw must be finite and positive.")

    _require_columns(system_profile, {"total_load_mw"}, "system_profile")
    _require_columns(
        nodal_peak_demands,
        {node_id_column, active_peak_column, reactive_peak_column},
        "nodal_peak_demands",
    )
    if system_profile.empty:
        raise ValueError("system_profile must contain at least one time step.")
    if nodal_peak_demands.empty:
        raise ValueError("nodal_peak_demands must contain at least one node.")
    if nodal_peak_demands[node_id_column].duplicated().any():
        raise ValueError(f"{node_id_column} values must be unique.")

    system_values = pd.to_numeric(system_profile["total_load_mw"], errors="coerce")
    peak_values = nodal_peak_demands[[active_peak_column, reactive_peak_column]].apply(
        pd.to_numeric, errors="coerce"
    )
    if (
        system_values.isna().any()
        or not system_values.map(math.isfinite).all()
        or peak_values.isna().any().any()
        or not peak_values.map(math.isfinite).all().all()
    ):
        raise ValueError("Load profiles and peak demands must be numeric and finite.")

    system_columns = [
        column
        for column in system_profile.columns
        if column
        not in {
            "load_multiplier",
            node_id_column,
            "peak_active_load_mw",
            "peak_reactive_load_mvar",
            "active_load_mw",
            "reactive_load_mvar",
        }
    ]
    profile = system_profile.loc[:, system_columns].copy()
    profile["load_multiplier"] = profile["total_load_mw"] / reference_system_peak_mw
    peaks = nodal_peak_demands[
        [node_id_column, active_peak_column, reactive_peak_column]
    ].rename(
        columns={
            active_peak_column: "peak_active_load_mw",
            reactive_peak_column: "peak_reactive_load_mvar",
        }
    )

    nodal = profile.merge(peaks, how="cross")
    nodal["active_load_mw"] = nodal["peak_active_load_mw"] * nodal["load_multiplier"]
    nodal["reactive_load_mvar"] = (
        nodal["peak_reactive_load_mvar"] * nodal["load_multiplier"]
    )
    nodal = nodal[
        [
            *system_columns,
            node_id_column,
            "load_multiplier",
            "peak_active_load_mw",
            "peak_reactive_load_mvar",
            "active_load_mw",
            "reactive_load_mvar",
        ]
    ]
    nodal.attrs.update(
        {
            "synthetic": True,
            "network_constraints_applied": False,
            "profile_method": "proportional_nodal_allocation",
        }
    )
    return nodal
