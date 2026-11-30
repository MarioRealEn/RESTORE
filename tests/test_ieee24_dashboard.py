from pathlib import Path

from restore.dashboard import build_dashboard_payload
from restore.data import load_ieee24_rts

DATA_DIRECTORY = Path(__file__).parents[1] / "data" / "external" / "ieee24-rts"


def test_dashboard_payload_matches_normalized_dataset() -> None:
    payload = build_dashboard_payload(load_ieee24_rts(DATA_DIRECTORY))

    assert payload["summary"] == {
        "buses": 24,
        "load_buses": 17,
        "generating_units": 32,
        "generator_rows": 33,
        "branches": 38,
        "transformers": 5,
        "peak_active_load_mw": 2850.0,
        "installed_capacity_mw": 3405.0,
    }
    assert len(payload["hourly_load_profile"]) == 52 * 7 * 24
    assert len(payload["topology"]["edges"]) < 38
    assert set(payload["topology"]["positions"]) == {
        "spring",
        "circular",
        "area",
        "voltage",
    }
    assert all(
        len(positions) == 24 for positions in payload["topology"]["positions"].values()
    )
