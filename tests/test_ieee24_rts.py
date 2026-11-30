from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from restore.data import load_ieee24_rts
from restore.visualization import plot_load_profiles, plot_static_overview

DATA_DIRECTORY = Path(__file__).parents[1] / "data" / "external" / "ieee24-rts"


def test_ieee24_rts_expected_dimensions_and_totals() -> None:
    data = load_ieee24_rts(DATA_DIRECTORY)

    assert len(data.buses) == 24
    assert len(data.generators) == 33
    assert len(data.branches) == 38
    assert len(data.generator_costs) == 33
    assert data.buses["pd_mw"].sum() == 2850
    assert data.generators["pmax_mw"].sum() == 3405
    assert data.branches["is_transformer"].sum() == 5


def test_hourly_load_profile_has_364_days() -> None:
    data = load_ieee24_rts(DATA_DIRECTORY)
    profile = data.build_hourly_load_profile()

    assert len(profile) == 52 * 7 * 24
    assert profile["week"].nunique() == 52
    assert profile["total_load_mw"].max() == 2850


def test_nodal_load_profiles_preserve_system_load() -> None:
    data = load_ieee24_rts(DATA_DIRECTORY)
    system_profile = data.build_hourly_load_profile()
    nodal_profile = data.build_nodal_load_profiles()

    assert len(nodal_profile) == 24 * 52 * 7 * 24
    nodal_total = nodal_profile.groupby("profile_hour")["active_load_mw"].sum()
    assert np.allclose(nodal_total, system_profile["total_load_mw"])

    peak_hour = int(system_profile["total_load_mw"].idxmax())
    peak_nodal = nodal_profile[nodal_profile["profile_hour"] == peak_hour].set_index(
        "bus_id"
    )
    buses = data.buses.set_index("bus_id")
    assert np.allclose(peak_nodal["active_load_mw"], buses["pd_mw"])
    assert np.allclose(peak_nodal["reactive_load_mvar"], buses["qd_mvar"])


def test_core_figures_render() -> None:
    data = load_ieee24_rts(DATA_DIRECTORY)
    overview, _ = plot_static_overview(data)
    profiles, _ = plot_load_profiles(data)

    overview.canvas.draw()
    profiles.canvas.draw()
    plt.close(overview)
    plt.close(profiles)
