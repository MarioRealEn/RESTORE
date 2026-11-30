# External data provenance

Raw external datasets are kept under this directory and are intentionally
ignored by Git. This tracked file points to the versioned provenance records
needed to reproduce them.

## IEEE 24-bus Reliability Test System

RESTORE combines two complementary representations of the same IEEE
Reliability Test System benchmark:

- The original RTS-79 chronological load and generation-reliability tables are
  downloaded from the University of Washington Power Systems Test Case Archive.
- The buses, branches, peak bus demands, generators, and cost data are read from
  MATPOWER 8.1's `case24_ieee_rts.m`. MATPOWER identifies this case as its
  power-flow representation of the IEEE Reliability Test System.

This is not a combination of an unrelated IEEE 24-bus network with RTS-79 load
data. The common 2,850 MW annual peak and 3,405 MW generation capacity are
validated by the loader.

The authoritative retrieval URLs and SHA-256 checksums are versioned in
[`scripts/download_ieee24_rts.py`](../../scripts/download_ieee24_rts.py). Full
table definitions, transformation assumptions, licensing caveats, and citations
are maintained in
[`docs/methodology/ieee24-rts-dataset.md`](../../docs/methodology/ieee24-rts-dataset.md).

Canonical MATPOWER paper:

> R. D. Zimmerman, C. E. Murillo-Sánchez, and R. J. Thomas, “MATPOWER:
> Steady-State Operations, Planning, and Analysis Tools for Power Systems
> Research and Education,” *IEEE Transactions on Power Systems*, vol. 26,
> no. 1, pp. 12–19, 2011. DOI:
> [10.1109/TPWRS.2010.2051168](https://doi.org/10.1109/TPWRS.2010.2051168).

Reproduce the local source files from the repository root with:

```powershell
uv run python scripts/download_ieee24_rts.py
```
