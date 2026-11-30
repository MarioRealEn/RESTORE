# RESTORE

**RESilient Topology Optimization for REcovery of Networks**

RESTORE is a PhD research project on resilient recovery and topology optimization for networked infrastructure. This repository currently contains the research environment, project documents, an IEEE 24-bus RTS loader and exploration dashboard, and reusable synthetic demand-profile generators. It does not yet contain the constrained power-system simulator, restoration models, or experiments.

## Repository structure

```text
configs/       Future configuration files
data/          Local or DVC-managed research data
docs/          Project documents, literature, notes, and methodology
experiments/   Future experiment specifications
notebooks/     Exploratory notebooks
papers/        Planned publication tracks and claim-evidence register
reports/       Decisions, weekly reviews, figures, tables, and templates
scripts/       Local tooling entry points
src/restore/   Reusable data, simulation-input, and visualization modules
tests/         Automated tests
```

## Python setup

Python 3.11 or newer and `uv` are required. From the repository root:

```bash
uv venv --python 3.11
uv sync
```

`uv sync` installs the project in editable mode together with the runtime and development dependencies recorded in `pyproject.toml`.

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If local PowerShell scripts are blocked by the machine's execution policy, use Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

Alternatively, keep using `uv run` without activating the environment; this requires no execution-policy change.

Activate it on Linux or macOS:

```bash
source .venv/bin/activate
```

Activation is optional when commands are prefixed with `uv run`. Useful checks include:

```bash
uv run python -c "import restore; print(restore.__name__)"
uv run mlflow --version
uv run dvc version
```

## MLflow

MLflow uses only local storage: `mlflow.db` for metadata and `mlartifacts/` for artifacts. It listens on `127.0.0.1`, so it is not exposed to other machines.

Start it on Windows:

```powershell
.\scripts\start_mlflow.ps1
```

If PowerShell blocks local scripts, run the equivalent command directly without changing the execution policy:

```powershell
uv run mlflow server --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlartifacts --host 127.0.0.1 --port 5000
```

Start it on Linux or macOS:

```bash
bash scripts/start_mlflow.sh
```

Open <http://127.0.0.1:5000> and confirm that the MLflow interface loads. From PowerShell, the endpoint can also be checked with:

```powershell
Invoke-WebRequest http://127.0.0.1:5000 -UseBasicParsing
```

Stop MLflow with `Ctrl+C` in the terminal that started it. If port 5000 is occupied, use another local port:

```powershell
.\scripts\start_mlflow.ps1 -Port 5001
```

```bash
bash scripts/start_mlflow.sh 5001
```

Do not commit the generated MLflow database, runs, or artifacts.

## DVC

DVC is initialized locally without a remote. It will later version large datasets, generated scenarios, and trained models. Source code and small configuration files remain in Git, while project documents and papers remain under `docs/`.

A secure DVC remote will be selected later. Do not commit cloud credentials or configure a remote until the storage and access policy is approved.

Check the current local state with:

```bash
uv run dvc status
```

## IEEE 24-bus RTS dataset

Download and checksum-verify the IEEE 24-bus Reliability Test System source files:

```powershell
uv run python scripts/download_ieee24_rts.py
```

Print a dataset summary and generate the standard exploratory figures:

```powershell
uv run python scripts/explore_ieee24_rts.py
```

Start the interactive plot dashboard on Windows:

```powershell
.\scripts\start_ieee24_dashboard.ps1
```

Open <http://localhost:3000>. The dashboard lets you select any combination of
topology, bus-demand, generation, branch-rating, load-profile, load-duration,
nodal time-series, and unit-reliability views. The nodal explorer compares
unaggregated hourly active or reactive load for selected buses over one week or
the complete 8,736-hour template, with CSV export. Plot-specific filters update
the workspace live, and **Generate selected PNGs** exports the current filtered
views. Stop the dashboard with `Ctrl+C`.

The launcher regenerates the browser payload from the local normalized data and
uses the Node.js runtime bundled with Codex when available. Use another port or
skip the dependency check with:

```powershell
.\scripts\start_ieee24_dashboard.ps1 -Port 3001
.\scripts\start_ieee24_dashboard.ps1 -SkipInstall
```

The raw data remain local under `data/external/ieee24-rts/`; figures and optional normalized CSV exports are written under `outputs/ieee24-rts/`. Both locations are ignored by Git. [`data/external/README.md`](data/external/README.md) records the connection between the original RTS-79 tables and MATPOWER's IEEE RTS representation, while [`docs/methodology/ieee24-rts-dataset.md`](docs/methodology/ieee24-rts-dataset.md) contains the full table definitions, provenance, caveats, citations, and Python examples. The system and nodal demand generators now live in `restore.simulation`; [`docs/methodology/synthetic-load-profiles.md`](docs/methodology/synthetic-load-profiles.md) documents how these unconstrained scenario inputs should connect to the future simulator.

## Zotero integration

The Python environment includes `pyzotero` with its optional MCP server. The
MCP dependency is kept on the compatible 1.x API until PyZotero migrates its
server to MCP 2.x. Zotero desktop must be running with **Settings → Advanced →
Allow other applications on this computer to communicate with Zotero** enabled
before the local library can be accessed.

The MCP server is read-only by default. Adding or changing library items also
requires Zotero 10 or newer and explicit local authorization from the Zotero
desktop application. API keys and local authorization values must never be
committed to this repository.

## JupyterLab

Launch JupyterLab from the repository root:

```bash
uv run jupyter lab
```

Notebooks are for exploration; reusable code should move to `src/restore/`.

## Documents and research records

- Official, administrative, funding, submission, and planning documents belong in `docs/project/`.
- Academic publications, preprints, and technical reports belong in `docs/papers/`.
- Literature notes belong in `docs/literature-notes/` and should begin from `PAPER_NOTE_TEMPLATE.md`.
- Stable methodology documentation will belong in `docs/methodology/`.
- Publication planning and claim tracking live under the top-level `papers/` directory.

## Confidentiality

This repository is assumed to be private. **Review the entire `docs/` directory before the repository is ever made public.** It may contain copyrighted research papers, confidential project documents, personal information, and unpublished research material.

Do not upload documents, data, credentials, or research outputs to external services without explicit authorization.

## Deliberately postponed

The initial environment intentionally excludes PyTorch, PyTorch Geometric, TensorFlow, pandapower, OpenDSS bindings, Gymnasium, Ray, Stable Baselines, other reinforcement-learning frameworks, power-system solvers, supply-chain simulators, example datasets, experiment implementations, reporting pipelines, and continuous integration. These will be introduced only when the corresponding research work begins.
