"""Load and normalize the IEEE 24-bus Reliability Test System data."""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from restore.simulation import (
    allocate_proportional_nodal_load,
    build_rts79_system_load_profile,
)

BUS_COLUMNS = (
    "bus_id",
    "bus_type",
    "pd_mw",
    "qd_mvar",
    "gs_mw_at_1_pu",
    "bs_mvar_at_1_pu",
    "area",
    "vm_pu",
    "va_deg",
    "base_kv",
    "zone",
    "vmax_pu",
    "vmin_pu",
)

GENERATOR_COLUMNS = (
    "bus_id",
    "pg_mw",
    "qg_mvar",
    "qmax_mvar",
    "qmin_mvar",
    "vg_pu",
    "mbase_mva",
    "status",
    "pmax_mw",
    "pmin_mw",
    "pc1_mw",
    "pc2_mw",
    "qc1min_mvar",
    "qc1max_mvar",
    "qc2min_mvar",
    "qc2max_mvar",
    "ramp_agc_mw_per_min",
    "ramp_10_mw",
    "ramp_30_mw",
    "ramp_q_mvar_per_min",
    "apf",
)

BRANCH_COLUMNS = (
    "from_bus",
    "to_bus",
    "r_pu",
    "x_pu",
    "b_pu",
    "rate_a_mva",
    "rate_b_mva",
    "rate_c_mva",
    "tap_ratio",
    "phase_shift_deg",
    "status",
    "angle_min_deg",
    "angle_max_deg",
)

GENERATOR_COST_COLUMNS = (
    "model",
    "startup_cost",
    "shutdown_cost",
    "n_cost_coefficients",
    "c2",
    "c1",
    "c0",
)

BUS_TYPE_LABELS = {1: "PQ", 2: "PV", 3: "reference", 4: "isolated"}

UNIT_FUEL_TYPES = {
    "U12": "Oil",
    "U20": "Oil",
    "U50": "Hydro",
    "U76": "Coal",
    "U100": "Oil",
    "U155": "Coal",
    "U197": "Oil",
    "U350": "Coal",
    "U400": "Nuclear",
    "SynCond": "Synchronous condenser",
}


@dataclass(slots=True)
class IEEE24RTSData:
    """Normalized tables from the RTS-79 archive and MATPOWER 24-bus case."""

    source_directory: Path
    base_mva: float
    annual_peak_load_mw: float
    buses: pd.DataFrame
    generators: pd.DataFrame
    branches: pd.DataFrame
    generator_costs: pd.DataFrame
    weekly_peak_load: pd.DataFrame
    daily_peak_load: pd.DataFrame
    hourly_peak_load: pd.DataFrame
    generation_reliability: pd.DataFrame

    def tables(self) -> dict[str, pd.DataFrame]:
        """Return all normalized source tables by name."""

        return {
            "buses": self.buses,
            "generators": self.generators,
            "branches": self.branches,
            "generator_costs": self.generator_costs,
            "weekly_peak_load": self.weekly_peak_load,
            "daily_peak_load": self.daily_peak_load,
            "hourly_peak_load": self.hourly_peak_load,
            "generation_reliability": self.generation_reliability,
        }

    def summary(self) -> pd.Series:
        """Return key dataset counts and power-system totals."""

        generating_units = self.generators[self.generators["pmax_mw"] > 0]
        return pd.Series(
            {
                "base_mva": self.base_mva,
                "buses": len(self.buses),
                "load_buses": int((self.buses["pd_mw"] > 0).sum()),
                "generator_rows": len(self.generators),
                "generating_units": len(generating_units),
                "branches": len(self.branches),
                "transformers": int(self.branches["is_transformer"].sum()),
                "peak_active_load_mw": float(self.buses["pd_mw"].sum()),
                "peak_reactive_load_mvar": float(self.buses["qd_mvar"].sum()),
                "installed_generation_capacity_mw": float(
                    generating_units["pmax_mw"].sum()
                ),
                "voltage_levels_kv": ", ".join(
                    f"{value:g}" for value in sorted(self.buses["base_kv"].unique())
                ),
                "areas": int(self.buses["area"].nunique()),
                "annual_profile_hours": 52 * 7 * 24,
            },
            name="value",
        )

    def build_hourly_load_profile(self) -> pd.DataFrame:
        """Construct the source's 52-week, 364-day (8,736-hour) load template."""

        return build_rts79_system_load_profile(
            self.annual_peak_load_mw,
            self.weekly_peak_load,
            self.daily_peak_load,
            self.hourly_peak_load,
        )

    def build_nodal_load_profiles(
        self, bus_ids: Iterable[int] | None = None
    ) -> pd.DataFrame:
        """Derive proportional active/reactive load histories for selected buses.

        RTS-79 provides one system-level chronological multiplier. This method
        applies that multiplier to each bus's MATPOWER peak demand; it does not
        create independent measured or forecast nodal behavior.
        """

        if bus_ids is None:
            selected_ids = self.buses["bus_id"].astype(int).tolist()
        else:
            selected_ids = list(dict.fromkeys(int(bus_id) for bus_id in bus_ids))
            if not selected_ids:
                raise ValueError("At least one bus identifier is required.")

        available_ids = set(self.buses["bus_id"].astype(int))
        unknown_ids = sorted(set(selected_ids) - available_ids)
        if unknown_ids:
            raise ValueError(f"Unknown bus identifiers: {unknown_ids}")

        buses = (
            self.buses.set_index("bus_id")
            .loc[selected_ids, ["pd_mw", "qd_mvar"]]
            .reset_index()
        )
        nodal = allocate_proportional_nodal_load(
            self.build_hourly_load_profile(),
            buses,
            reference_system_peak_mw=self.annual_peak_load_mw,
        )
        return nodal[
            [
                "profile_hour",
                "week",
                "day_index",
                "day_name",
                "hour",
                "season",
                "day_type",
                "bus_id",
                "load_multiplier",
                "peak_active_load_mw",
                "peak_reactive_load_mvar",
                "active_load_mw",
                "reactive_load_mvar",
            ]
        ]

    def export_csv(self, output_directory: str | Path) -> list[Path]:
        """Export every normalized table, plus the reconstructed load profile, to CSV."""

        destination = Path(output_directory)
        destination.mkdir(parents=True, exist_ok=True)
        exported: list[Path] = []
        for name, table in self.tables().items():
            path = destination / f"{name}.csv"
            table.to_csv(path, index=False)
            exported.append(path)

        profile_path = destination / "hourly_load_profile.csv"
        self.build_hourly_load_profile().to_csv(profile_path, index=False)
        exported.append(profile_path)
        return exported


def _default_data_directory() -> Path:
    working_directory = Path.cwd() / "data" / "external" / "ieee24-rts"
    if working_directory.exists():
        return working_directory
    return Path(__file__).resolve().parents[3] / "data" / "external" / "ieee24-rts"


def _parse_matpower_matrix(
    text: str, matrix_name: str, columns: tuple[str, ...]
) -> tuple[pd.DataFrame, list[str]]:
    match = re.search(
        rf"mpc\.{re.escape(matrix_name)}\s*=\s*\[(.*?)\];",
        text,
        flags=re.DOTALL,
    )
    if match is None:
        raise ValueError(f"MATPOWER matrix mpc.{matrix_name} was not found.")

    rows: list[list[float]] = []
    comments: list[str] = []
    for raw_line in match.group(1).splitlines():
        values_text, _, comment = raw_line.partition("%")
        values_text = values_text.strip().rstrip(";").strip()
        if not values_text:
            continue
        values = [float(value) for value in values_text.split()]
        if len(values) != len(columns):
            raise ValueError(
                f"mpc.{matrix_name} row has {len(values)} values; "
                f"expected {len(columns)}: {raw_line!r}"
            )
        rows.append(values)
        comments.append(comment.strip())

    return pd.DataFrame(rows, columns=columns), comments


def _parse_matpower_case(
    path: Path,
) -> tuple[float, pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    text = path.read_text(encoding="utf-8")
    base_match = re.search(r"mpc\.baseMVA\s*=\s*([0-9.]+)\s*;", text)
    if base_match is None:
        raise ValueError("MATPOWER baseMVA was not found.")

    buses, _ = _parse_matpower_matrix(text, "bus", BUS_COLUMNS)
    generators, generator_comments = _parse_matpower_matrix(
        text, "gen", GENERATOR_COLUMNS
    )
    branches, _ = _parse_matpower_matrix(text, "branch", BRANCH_COLUMNS)
    generator_costs, _ = _parse_matpower_matrix(text, "gencost", GENERATOR_COST_COLUMNS)

    buses[["bus_id", "bus_type", "area", "zone"]] = buses[
        ["bus_id", "bus_type", "area", "zone"]
    ].astype(int)
    buses["bus_type_label"] = buses["bus_type"].map(BUS_TYPE_LABELS)

    generators[["bus_id", "status"]] = generators[["bus_id", "status"]].astype(int)
    generators.insert(0, "generator_id", range(1, len(generators) + 1))
    generators["unit_code"] = [comment.split()[0] for comment in generator_comments]
    generators["fuel_type"] = (
        generators["unit_code"].map(UNIT_FUEL_TYPES).fillna("Unknown")
    )

    branches[["from_bus", "to_bus", "status"]] = branches[
        ["from_bus", "to_bus", "status"]
    ].astype(int)
    branches.insert(0, "branch_id", range(1, len(branches) + 1))
    branches["is_transformer"] = branches["tap_ratio"] != 0
    branches["branch_type"] = branches["is_transformer"].map(
        {True: "transformer", False: "line"}
    )
    endpoint_low = branches[["from_bus", "to_bus"]].min(axis=1)
    endpoint_high = branches[["from_bus", "to_bus"]].max(axis=1)
    branches["parallel_circuit"] = (
        branches.assign(_low=endpoint_low, _high=endpoint_high)
        .groupby(["_low", "_high"])
        .cumcount()
        + 1
    )

    generator_costs[["model", "n_cost_coefficients"]] = generator_costs[
        ["model", "n_cost_coefficients"]
    ].astype(int)
    generator_costs.insert(0, "generator_id", range(1, len(generator_costs) + 1))
    generator_costs.insert(1, "bus_id", generators["bus_id"])
    generator_costs["unit_code"] = generators["unit_code"]

    if len(generator_costs) != len(generators):
        raise ValueError("Generator and generator-cost row counts do not match.")

    return float(base_match.group(1)), buses, generators, branches, generator_costs


def _parse_rts79(
    path: Path,
) -> tuple[float, pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    text = path.read_text(encoding="utf-8", errors="replace")
    annual_match = re.search(r"Annual peak load:\s*([0-9.]+)\s*MW", text)
    if annual_match is None:
        raise ValueError("RTS-79 annual peak load was not found.")

    weekly_section = text.split("Table 1:", maxsplit=1)[1].split(
        "Table 2:", maxsplit=1
    )[0]
    weekly_records: list[dict[str, float | int]] = []
    for line in weekly_section.splitlines():
        values = re.findall(r"\d+(?:\.\d+)?", line)
        if len(values) == 8:
            for index in range(0, 8, 2):
                weekly_records.append(
                    {"week": int(values[index]), "percent": float(values[index + 1])}
                )
    weekly = pd.DataFrame(weekly_records).sort_values("week").reset_index(drop=True)

    daily_section = text.split("Table 2:", maxsplit=1)[1].split("Table 3:", maxsplit=1)[
        0
    ]
    daily_records: list[dict[str, float | str]] = []
    for line in daily_section.splitlines():
        match = re.match(
            r"^\s*(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\s+([0-9.]+)\s*$",
            line,
        )
        if match:
            daily_records.append(
                {"day_name": match.group(1), "percent": float(match.group(2))}
            )
    daily = pd.DataFrame(daily_records)

    hourly_section = text.split("Table 3:", maxsplit=1)[1].split(
        "II. Generation System data:", maxsplit=1
    )[0]
    hourly_records: list[dict[str, float | int | str]] = []
    hourly_pattern = re.compile(
        r"^\s*(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$"
    )
    for line in hourly_section.splitlines():
        match = hourly_pattern.match(line)
        if match:
            values = [float(value) for value in match.groups()[1:]]
            hourly_records.append(
                {
                    "hour": len(hourly_records),
                    "hour_label": match.group(1).strip(),
                    "winter_weekday_percent": values[0],
                    "winter_weekend_percent": values[1],
                    "summer_weekday_percent": values[2],
                    "summer_weekend_percent": values[3],
                    "spring_fall_weekday_percent": values[4],
                    "spring_fall_weekend_percent": values[5],
                }
            )
    hourly = pd.DataFrame(hourly_records)

    generation_records: list[dict[str, float | int | str]] = []
    generation_pattern = re.compile(
        r"^\s*(Oil|Hydro|Coal|Nuclear)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$"
    )
    for line in text.split("II. Generation System data:", maxsplit=1)[1].splitlines():
        match = generation_pattern.match(line)
        if match:
            fuel, capacity, count, mttf, mttr = match.groups()
            generation_records.append(
                {
                    "fuel_type": fuel,
                    "unit_capacity_mw": float(capacity),
                    "unit_count": int(count),
                    "mttf_hours": float(mttf),
                    "mttr_hours": float(mttr),
                    "total_capacity_mw": float(capacity) * int(count),
                    "forced_outage_rate": float(mttr) / (float(mttf) + float(mttr)),
                }
            )
    generation = pd.DataFrame(generation_records)

    expected_lengths = {"weekly": 52, "daily": 7, "hourly": 24, "generation": 9}
    actual_lengths = {
        "weekly": len(weekly),
        "daily": len(daily),
        "hourly": len(hourly),
        "generation": len(generation),
    }
    if actual_lengths != expected_lengths:
        raise ValueError(
            f"Unexpected RTS-79 table sizes: {actual_lengths}; expected {expected_lengths}."
        )

    return float(annual_match.group(1)), weekly, daily, hourly, generation


def _validate(data: IEEE24RTSData) -> None:
    bus_ids = set(data.buses["bus_id"])
    referenced_buses = (
        set(data.generators["bus_id"])
        | set(data.branches["from_bus"])
        | set(data.branches["to_bus"])
    )
    if not referenced_buses <= bus_ids:
        raise ValueError(
            f"Dataset references unknown buses: {sorted(referenced_buses - bus_ids)}"
        )
    if not data.buses["bus_id"].is_unique:
        raise ValueError("Bus identifiers are not unique.")
    if len(data.buses) != 24 or len(data.branches) != 38:
        raise ValueError("Expected the single-area 24-bus, 38-branch RTS case.")
    if abs(data.buses["pd_mw"].sum() - data.annual_peak_load_mw) > 1e-9:
        raise ValueError(
            "MATPOWER bus load does not match the RTS-79 annual peak load."
        )
    if abs(data.generators["pmax_mw"].sum() - 3405.0) > 1e-9:
        raise ValueError("Unexpected installed generating capacity.")


def load_ieee24_rts(data_directory: str | Path | None = None) -> IEEE24RTSData:
    """Load the locally downloaded IEEE 24-bus RTS source files.

    Run ``uv run python scripts/download_ieee24_rts.py`` if the files are absent.
    """

    source_directory = (
        Path(data_directory).expanduser().resolve()
        if data_directory is not None
        else _default_data_directory().resolve()
    )
    matpower_path = source_directory / "case24_ieee_rts.m"
    reliability_path = source_directory / "ieeerts79.txt"
    missing = [path for path in (matpower_path, reliability_path) if not path.is_file()]
    if missing:
        missing_text = ", ".join(str(path) for path in missing)
        raise FileNotFoundError(
            f"Missing IEEE 24-bus RTS source file(s): {missing_text}. "
            "Run `uv run python scripts/download_ieee24_rts.py`."
        )

    base_mva, buses, generators, branches, generator_costs = _parse_matpower_case(
        matpower_path
    )
    annual_peak, weekly, daily, hourly, reliability = _parse_rts79(reliability_path)
    data = IEEE24RTSData(
        source_directory=source_directory,
        base_mva=base_mva,
        annual_peak_load_mw=annual_peak,
        buses=buses,
        generators=generators,
        branches=branches,
        generator_costs=generator_costs,
        weekly_peak_load=weekly,
        daily_peak_load=daily,
        hourly_peak_load=hourly,
        generation_reliability=reliability,
    )
    _validate(data)
    return data
