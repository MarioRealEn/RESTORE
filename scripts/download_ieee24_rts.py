"""Download and verify the source files used for the IEEE 24-bus RTS dataset."""

from __future__ import annotations

import argparse
import hashlib
import shutil
from dataclasses import dataclass
from pathlib import Path
from urllib.request import Request, urlopen


@dataclass(frozen=True, slots=True)
class SourceFile:
    filename: str
    url: str
    sha256: str


SOURCES = (
    SourceFile(
        filename="ieeerts79.txt",
        url="https://labs.ece.uw.edu/pstca/rts/rts79/ieeerts79.txt",
        sha256="b732bc2720526a6e9b14f95ecff078cc946adf5654bc3576a099f89efd6e1ddc",
    ),
    SourceFile(
        filename="case24_ieee_rts.m",
        url=(
            "https://raw.githubusercontent.com/MATPOWER/matpower/8.1/"
            "data/case24_ieee_rts.m"
        ),
        sha256="a383a9001fd03ab54b2bc590364a71119fd07e82ab814adfd824ce08f9eb26ce",
    ),
)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download_source(source: SourceFile, destination: Path, *, force: bool) -> Path:
    target = destination / source.filename
    if target.exists() and not force:
        actual_hash = _sha256(target)
        if actual_hash != source.sha256:
            raise RuntimeError(
                f"{target} exists but has SHA-256 {actual_hash}; expected {source.sha256}. "
                "Use --force only if replacing it is intentional."
            )
        print(f"verified  {target}")
        return target

    temporary = target.with_suffix(target.suffix + ".part")
    request = Request(source.url, headers={"User-Agent": "RESTORE-research/0.1"})
    try:
        with urlopen(request) as response, temporary.open("wb") as output:
            shutil.copyfileobj(response, output)
        actual_hash = _sha256(temporary)
        if actual_hash != source.sha256:
            raise RuntimeError(
                f"Checksum mismatch for {source.url}: got {actual_hash}, "
                f"expected {source.sha256}."
            )
        temporary.replace(target)
    finally:
        temporary.unlink(missing_ok=True)

    print(f"downloaded {target}")
    return target


def main() -> None:
    repository_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Download and verify the IEEE 24-bus RTS source files."
    )
    parser.add_argument(
        "--destination",
        type=Path,
        default=repository_root / "data" / "external" / "ieee24-rts",
        help="Destination directory (default: data/external/ieee24-rts).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Replace an existing file even when its checksum differs.",
    )
    args = parser.parse_args()

    args.destination.mkdir(parents=True, exist_ok=True)
    for source in SOURCES:
        download_source(source, args.destination, force=args.force)


if __name__ == "__main__":
    main()
