from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from restore.data import load_ieee24_rts
from restore.simulation import (
    allocate_proportional_nodal_load,
    build_rts79_system_load_profile,
)

DATA_DIRECTORY = Path(__file__).parents[1] / "data" / "external" / "ieee24-rts"


def test_system_profile_module_matches_dataset_convenience_method() -> None:
    data = load_ieee24_rts(DATA_DIRECTORY)

    direct = build_rts79_system_load_profile(
        data.annual_peak_load_mw,
        data.weekly_peak_load,
        data.daily_peak_load,
        data.hourly_peak_load,
    )

    pd.testing.assert_frame_equal(direct, data.build_hourly_load_profile())
    assert direct.attrs["synthetic"] is True
    assert direct.attrs["network_constraints_applied"] is False


def test_generic_nodal_allocation_preserves_a_system_profile() -> None:
    system_profile = pd.DataFrame(
        {
            "profile_hour": [0, 1, 2],
            "total_load_mw": [50.0, 75.0, 100.0],
        }
    )
    node_peaks = pd.DataFrame(
        {
            "node": ["north", "south"],
            "active_peak": [40.0, 60.0],
            "reactive_peak": [8.0, 12.0],
        }
    )

    nodal = allocate_proportional_nodal_load(
        system_profile,
        node_peaks,
        reference_system_peak_mw=100.0,
        node_id_column="node",
        active_peak_column="active_peak",
        reactive_peak_column="reactive_peak",
    )

    totals = nodal.groupby("profile_hour")["active_load_mw"].sum()
    assert np.allclose(totals, system_profile["total_load_mw"])
    assert nodal.attrs["network_constraints_applied"] is False


def test_nodal_allocation_rejects_an_invalid_reference_peak() -> None:
    with pytest.raises(ValueError, match="finite and positive"):
        allocate_proportional_nodal_load(
            pd.DataFrame({"total_load_mw": [10.0]}),
            pd.DataFrame({"bus_id": [1], "pd_mw": [10.0], "qd_mvar": [2.0]}),
            reference_system_peak_mw=0.0,
        )
