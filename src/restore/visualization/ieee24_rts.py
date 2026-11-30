"""Visualization helpers for the IEEE 24-bus Reliability Test System."""

from __future__ import annotations

from collections.abc import Mapping

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.lines import Line2D

from restore.data.ieee24_rts import IEEE24RTSData

FUEL_COLORS = {
    "Coal": "#4c4c4c",
    "Hydro": "#2b8cbe",
    "Nuclear": "#756bb1",
    "Oil": "#e6550d",
    "Synchronous condenser": "#969696",
    "Unknown": "#bdbdbd",
}


def _get_figure_and_axis(
    ax: Axes | None, *, figsize: tuple[float, float]
) -> tuple[Figure, Axes]:
    if ax is None:
        figure, axis = plt.subplots(figsize=figsize, constrained_layout=True)
        return figure, axis
    return ax.figure, ax


def build_network_graph(data: IEEE24RTSData) -> nx.Graph:
    """Build a graph with parallel circuits aggregated into edge attributes."""

    graph = nx.Graph()
    generation_by_bus = data.generators.groupby("bus_id")["pmax_mw"].sum()
    for bus in data.buses.itertuples(index=False):
        graph.add_node(
            int(bus.bus_id),
            bus_type=bus.bus_type_label,
            load_mw=float(bus.pd_mw),
            generation_capacity_mw=float(generation_by_bus.get(bus.bus_id, 0.0)),
            voltage_kv=float(bus.base_kv),
            area=int(bus.area),
        )

    branches = data.branches.assign(
        endpoint_low=data.branches[["from_bus", "to_bus"]].min(axis=1),
        endpoint_high=data.branches[["from_bus", "to_bus"]].max(axis=1),
    )
    grouped = branches.groupby(["endpoint_low", "endpoint_high"], sort=False)
    for (from_bus, to_bus), circuits in grouped:
        graph.add_edge(
            int(from_bus),
            int(to_bus),
            circuits=len(circuits),
            total_rate_a_mva=float(circuits["rate_a_mva"].sum()),
            contains_transformer=bool(circuits["is_transformer"].any()),
            branch_ids=tuple(int(value) for value in circuits["branch_id"]),
        )
    return graph


def _layout_positions(
    graph: nx.Graph, layout: str, *, seed: int
) -> Mapping[int, np.ndarray]:
    if layout == "spring":
        return nx.spring_layout(graph, seed=seed, weight=None)
    if layout == "circular":
        return nx.circular_layout(graph)
    if layout == "area":
        return nx.multipartite_layout(graph, subset_key="area", align="vertical")
    if layout == "voltage":
        voltage_levels = sorted({graph.nodes[node]["voltage_kv"] for node in graph})
        positions: dict[int, np.ndarray] = {}
        for level_index, voltage in enumerate(voltage_levels):
            nodes = sorted(
                node for node in graph if graph.nodes[node]["voltage_kv"] == voltage
            )
            x_positions = np.linspace(-1.0, 1.0, len(nodes))
            for x_position, node in zip(x_positions, nodes, strict=True):
                positions[node] = np.array([x_position, float(level_index)])
        return positions
    raise ValueError("layout must be one of: spring, circular, area, voltage")


def plot_network(
    data: IEEE24RTSData,
    *,
    layout: str = "spring",
    node_metric: str = "load_mw",
    seed: int = 24,
    ax: Axes | None = None,
) -> tuple[Figure, Axes]:
    """Plot the network using a deterministic, explicitly non-geographic layout."""

    graph = build_network_graph(data)
    positions = _layout_positions(graph, layout, seed=seed)
    figure, axis = _get_figure_and_axis(ax, figsize=(11, 8))

    available_metrics = {
        "load_mw": "Load (MW)",
        "generation_capacity_mw": "Generation capacity (MW)",
        "voltage_kv": "Nominal voltage (kV)",
        "area": "RTS area",
    }
    if node_metric not in available_metrics:
        raise ValueError(f"node_metric must be one of: {', '.join(available_metrics)}")

    node_values = np.array(
        [graph.nodes[node][node_metric] for node in graph], dtype=float
    )
    total_activity = np.array(
        [
            graph.nodes[node]["load_mw"] + graph.nodes[node]["generation_capacity_mw"]
            for node in graph
        ],
        dtype=float,
    )
    activity_scale = (
        total_activity / total_activity.max()
        if total_activity.max()
        else total_activity
    )
    node_sizes = 350 + 950 * np.sqrt(activity_scale)

    edge_widths = [1.2 + 0.9 * graph.edges[edge]["circuits"] for edge in graph.edges]
    edge_colors = [
        "#d95f0e" if graph.edges[edge]["contains_transformer"] else "#737373"
        for edge in graph.edges
    ]
    nx.draw_networkx_edges(
        graph,
        positions,
        ax=axis,
        width=edge_widths,
        edge_color=edge_colors,
        alpha=0.8,
    )
    nodes = nx.draw_networkx_nodes(
        graph,
        positions,
        ax=axis,
        node_size=node_sizes,
        node_color=node_values,
        cmap="viridis",
        edgecolors="white",
        linewidths=1.3,
    )
    nx.draw_networkx_labels(
        graph,
        positions,
        ax=axis,
        font_size=9,
        font_weight="bold",
        font_color="#252525",
        bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.75, "pad": 0.15},
    )
    figure.colorbar(nodes, ax=axis, shrink=0.75, label=available_metrics[node_metric])
    axis.legend(
        handles=[
            Line2D([0], [0], color="#737373", lw=2, label="Line/cable"),
            Line2D([0], [0], color="#d95f0e", lw=2, label="Transformer"),
        ],
        loc="best",
        frameon=False,
    )
    axis.set_title(f"IEEE 24-bus RTS topology ({layout} layout; non-geographic)")
    axis.set_axis_off()
    return figure, axis


def plot_bus_loads(
    data: IEEE24RTSData, *, ax: Axes | None = None
) -> tuple[Figure, Axes]:
    """Plot active and reactive peak demand at every bus."""

    figure, axis = _get_figure_and_axis(ax, figsize=(12, 5))
    buses = data.buses.sort_values("bus_id")
    x_values = np.arange(len(buses))
    width = 0.42
    axis.bar(x_values - width / 2, buses["pd_mw"], width, label="Active load (MW)")
    axis.bar(
        x_values + width / 2, buses["qd_mvar"], width, label="Reactive load (MVAr)"
    )
    axis.set_xticks(x_values, buses["bus_id"].astype(str))
    axis.set_xlabel("Bus")
    axis.set_ylabel("Peak demand")
    axis.set_title("Peak demand by bus")
    axis.grid(axis="y", alpha=0.25)
    axis.legend(frameon=False)
    return figure, axis


def plot_generation_capacity(
    data: IEEE24RTSData, *, ax: Axes | None = None
) -> tuple[Figure, Axes]:
    """Plot installed active-power capacity by bus and fuel type."""

    figure, axis = _get_figure_and_axis(ax, figsize=(11, 5))
    generating_units = data.generators[data.generators["pmax_mw"] > 0]
    capacity = generating_units.pivot_table(
        index="bus_id",
        columns="fuel_type",
        values="pmax_mw",
        aggfunc="sum",
        fill_value=0,
    ).sort_index()
    colors = [
        FUEL_COLORS.get(column, FUEL_COLORS["Unknown"]) for column in capacity.columns
    ]
    capacity.plot(kind="bar", stacked=True, ax=axis, color=colors, width=0.8)
    axis.set_xlabel("Generator bus")
    axis.set_ylabel("Installed capacity (MW)")
    axis.set_title("Installed generation capacity")
    axis.grid(axis="y", alpha=0.25)
    axis.legend(title="Fuel", frameon=False, ncols=min(4, len(capacity.columns)))
    return figure, axis


def plot_branch_ratings(
    data: IEEE24RTSData, *, ax: Axes | None = None
) -> tuple[Figure, Axes]:
    """Plot normal branch ratings for every individual circuit."""

    figure, axis = _get_figure_and_axis(ax, figsize=(10, 10))
    branches = data.branches.sort_values("rate_a_mva", ascending=True).copy()
    branches["label"] = branches.apply(
        lambda row: (
            f"{int(row.from_bus)}-{int(row.to_bus)} c{int(row.parallel_circuit)}"
        ),
        axis=1,
    )
    colors = branches["is_transformer"].map({True: "#d95f0e", False: "#737373"})
    axis.barh(branches["label"], branches["rate_a_mva"], color=colors)
    axis.set_xlabel("Normal rating, rate A (MVA)")
    axis.set_ylabel("Branch circuit")
    axis.set_title("Branch thermal ratings")
    axis.grid(axis="x", alpha=0.25)
    axis.legend(
        handles=[
            Line2D([0], [0], color="#737373", lw=6, label="Line/cable"),
            Line2D([0], [0], color="#d95f0e", lw=6, label="Transformer"),
        ],
        loc="lower right",
        frameon=False,
    )
    return figure, axis


def plot_load_profiles(data: IEEE24RTSData) -> tuple[Figure, np.ndarray]:
    """Plot weekly, daily, and seasonal hourly load multipliers."""

    figure, axes = plt.subplots(3, 1, figsize=(12, 12), constrained_layout=True)
    weekly = data.weekly_peak_load
    axes[0].plot(weekly["week"], weekly["percent"], marker="o", markersize=3)
    axes[0].set(title="Weekly peak profile", xlabel="Week", ylabel="Annual peak (%)")
    axes[0].grid(alpha=0.25)

    daily = data.daily_peak_load
    axes[1].bar(daily["day_name"], daily["percent"], color="#3182bd")
    axes[1].set(title="Daily peak profile", ylabel="Weekly peak (%)")
    axes[1].tick_params(axis="x", rotation=25)
    axes[1].grid(axis="y", alpha=0.25)

    hourly = data.hourly_peak_load
    season_colors = {"winter": "#3182bd", "summer": "#e6550d", "spring_fall": "#31a354"}
    for season, color in season_colors.items():
        for day_type, line_style in (("weekday", "-"), ("weekend", "--")):
            axes[2].plot(
                hourly["hour"],
                hourly[f"{season}_{day_type}_percent"],
                color=color,
                linestyle=line_style,
                label=f"{season.replace('_', '/').title()} {day_type}",
            )
    axes[2].set(
        title="Seasonal hourly profiles",
        xlabel="Hour beginning",
        ylabel="Daily peak (%)",
        xticks=range(0, 24, 2),
    )
    axes[2].grid(alpha=0.25)
    axes[2].legend(frameon=False, ncols=2)
    return figure, axes


def plot_generation_reliability(
    data: IEEE24RTSData, *, ax: Axes | None = None
) -> tuple[Figure, Axes]:
    """Plot unit capacity against forced-outage rate for each source unit class."""

    figure, axis = _get_figure_and_axis(ax, figsize=(9, 6))
    reliability = data.generation_reliability
    for row in reliability.itertuples(index=False):
        axis.scatter(
            row.unit_capacity_mw,
            row.forced_outage_rate * 100,
            s=90 + row.unit_count * 35,
            color=FUEL_COLORS.get(row.fuel_type, FUEL_COLORS["Unknown"]),
            alpha=0.85,
            edgecolor="white",
            linewidth=1,
        )
        axis.annotate(
            f"{row.fuel_type} {row.unit_capacity_mw:g} MW\n{row.unit_count} unit(s)",
            (row.unit_capacity_mw, row.forced_outage_rate * 100),
            xytext=(5, 5),
            textcoords="offset points",
            fontsize=8,
        )
    axis.set_xlabel("Capacity of each unit (MW)")
    axis.set_ylabel("Forced-outage rate (%)")
    axis.set_title("RTS-79 generating-unit reliability classes")
    axis.margins(x=0.08, y=0.12)
    axis.grid(alpha=0.25)
    return figure, axis


def plot_static_overview(
    data: IEEE24RTSData, *, layout: str = "spring"
) -> tuple[Figure, np.ndarray]:
    """Create a compact four-panel overview of the static network case."""

    figure, axes = plt.subplots(2, 2, figsize=(18, 13), constrained_layout=True)
    plot_network(data, layout=layout, ax=axes[0, 0])
    plot_bus_loads(data, ax=axes[0, 1])
    plot_generation_capacity(data, ax=axes[1, 0])

    branches = data.branches.groupby("branch_type")["rate_a_mva"].agg(
        ["min", "median", "max"]
    )
    branches.plot(kind="bar", ax=axes[1, 1], color=["#9ecae1", "#4292c6", "#08519c"])
    axes[1, 1].set_title("Branch thermal ratings by equipment type")
    axes[1, 1].set_xlabel("")
    axes[1, 1].set_ylabel("Normal rating, rate A (MVA)")
    axes[1, 1].tick_params(axis="x", rotation=0)
    axes[1, 1].grid(axis="y", alpha=0.25)
    axes[1, 1].legend(frameon=False)
    return figure, axes
