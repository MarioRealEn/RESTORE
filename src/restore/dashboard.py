"""Browser data contract for the local IEEE 24-bus RTS dashboard."""

from __future__ import annotations

import json

import networkx as nx
import numpy as np
import pandas as pd

from restore.data import IEEE24RTSData
from restore.visualization import build_network_graph


def _records(frame: pd.DataFrame) -> list[dict[str, object]]:
    """Convert a frame into JSON-native records without NumPy scalars."""

    return json.loads(frame.to_json(orient="records"))


def _positions(data: IEEE24RTSData) -> dict[str, dict[str, list[float]]]:
    graph = build_network_graph(data)
    positions: dict[str, dict[int, np.ndarray]] = {
        "spring": nx.spring_layout(graph, seed=24, weight=None),
        "circular": nx.circular_layout(graph),
        "area": nx.multipartite_layout(graph, subset_key="area", align="vertical"),
    }

    voltage_positions: dict[int, np.ndarray] = {}
    levels = sorted({graph.nodes[node]["voltage_kv"] for node in graph})
    for level_index, voltage in enumerate(levels):
        nodes = sorted(
            node for node in graph if graph.nodes[node]["voltage_kv"] == voltage
        )
        for x_position, node in zip(
            np.linspace(-1.0, 1.0, len(nodes)), nodes, strict=True
        ):
            voltage_positions[node] = np.array([x_position, float(level_index)])
    positions["voltage"] = voltage_positions

    return {
        layout: {
            str(node): [round(float(point[0]), 6), round(float(point[1]), 6)]
            for node, point in layout_positions.items()
        }
        for layout, layout_positions in positions.items()
    }


def build_dashboard_payload(data: IEEE24RTSData) -> dict[str, object]:
    """Build the stable dashboard data contract from normalized source tables."""

    graph = build_network_graph(data)
    topology_edges = [
        {
            "from_bus": int(source),
            "to_bus": int(target),
            "circuits": int(attributes["circuits"]),
            "total_rate_a_mva": float(attributes["total_rate_a_mva"]),
            "contains_transformer": bool(attributes["contains_transformer"]),
            "branch_ids": list(attributes["branch_ids"]),
        }
        for source, target, attributes in graph.edges(data=True)
    ]
    hourly_profile = data.build_hourly_load_profile()
    profile_columns = [
        "profile_hour",
        "week",
        "day_name",
        "hour",
        "season",
        "day_type",
        "total_load_mw",
    ]

    return {
        "metadata": {
            "name": "IEEE 24-bus Reliability Test System",
            "variant": "RTS-79 single-area static network and load model",
            "base_mva": data.base_mva,
            "annual_peak_load_mw": data.annual_peak_load_mw,
            "profile_hours": len(hourly_profile),
        },
        "summary": {
            "buses": len(data.buses),
            "load_buses": int(data.buses["pd_mw"].gt(0).sum()),
            "generating_units": int(data.generators["pmax_mw"].gt(0).sum()),
            "generator_rows": len(data.generators),
            "branches": len(data.branches),
            "transformers": int(data.branches["is_transformer"].sum()),
            "peak_active_load_mw": float(data.buses["pd_mw"].sum()),
            "installed_capacity_mw": float(data.generators["pmax_mw"].sum()),
        },
        "buses": _records(data.buses),
        "generators": _records(data.generators),
        "branches": _records(data.branches),
        "generator_costs": _records(data.generator_costs),
        "weekly_peak_load": _records(data.weekly_peak_load),
        "daily_peak_load": _records(data.daily_peak_load),
        "hourly_peak_load": _records(data.hourly_peak_load),
        "hourly_load_profile": _records(hourly_profile[profile_columns]),
        "generation_reliability": _records(data.generation_reliability),
        "topology": {"edges": topology_edges, "positions": _positions(data)},
    }
