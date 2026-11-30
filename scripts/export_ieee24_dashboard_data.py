"""Export browser-ready IEEE 24-bus RTS data for the local dashboard."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from restore.dashboard import build_dashboard_payload
from restore.data import load_ieee24_rts


def main() -> None:
    repository_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=None)
    parser.add_argument(
        "--output",
        type=Path,
        default=repository_root / "dashboard" / "public" / "data" / "ieee24-rts.json",
    )
    args = parser.parse_args()

    payload = build_dashboard_payload(load_ieee24_rts(args.data_dir))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    print(f"wrote     {args.output}")



if __name__ == "__main__":
    main()
