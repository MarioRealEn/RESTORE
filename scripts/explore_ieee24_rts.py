"""Print a summary and create exploratory figures for the IEEE 24-bus RTS."""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt

from restore.data import load_ieee24_rts
from restore.visualization import (
    plot_branch_ratings,
    plot_generation_reliability,
    plot_load_profiles,
    plot_static_overview,
)


def main() -> None:
    repository_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=None)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=repository_root / "outputs" / "ieee24-rts",
        help="Directory for generated PNGs.",
    )
    parser.add_argument(
        "--layout",
        choices=("spring", "circular", "area", "voltage"),
        default="spring",
    )
    parser.add_argument(
        "--show", action="store_true", help="Show figures interactively."
    )
    parser.add_argument(
        "--export-csv",
        action="store_true",
        help="Also export normalized tables and the 8,736-hour load profile.",
    )
    args = parser.parse_args()

    data = load_ieee24_rts(args.data_dir)
    print(data.summary().to_string())

    figures = {
        "static_overview.png": plot_static_overview(data, layout=args.layout)[0],
        "branch_ratings.png": plot_branch_ratings(data)[0],
        "load_profiles.png": plot_load_profiles(data)[0],
        "generation_reliability.png": plot_generation_reliability(data)[0],
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for filename, figure in figures.items():
        path = args.output_dir / filename
        figure.savefig(path, dpi=160, bbox_inches="tight")
        print(f"wrote     {path}")

    if args.export_csv:
        for path in data.export_csv(args.output_dir / "tables"):
            print(f"wrote     {path}")

    if args.show:
        plt.show()
    else:
        for figure in figures.values():
            plt.close(figure)


if __name__ == "__main__":
    main()
