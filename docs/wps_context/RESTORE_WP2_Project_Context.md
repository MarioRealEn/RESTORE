# RESTORE - WP2 Project Context and Working Specification

**Project:** RESTORE - RESilient Topology Optimization for REcovery of Networks  
**Programme:** VLAIO Baekeland Mandate  
**WP covered:** WP2 - World Modelling and Prediction  
**Domain:** Energy systems  
**Project start:** 1 August 2026  
**Formal WP2 period:** M12-M24, approximately July 2027-July 2028  
**Last updated:** 24 August 2026

## 1. Purpose and source hierarchy

This document is the main context source for a ChatGPT Project supporting WP2 of RESTORE. It combines:

1. **Binding proposal content:** commitments in the submitted RESTORE Baekeland proposal.
2. **Current project context:** post-submission facts, including the confirmed project start of 1 August 2026.
3. **Working clarifications:** decisions made after submission. These are labelled and must not be confused with formal VLAIO commitments.

When supporting WP2:

- Keep topology change, heterogeneity, physical consistency and disruption generalisation central.
- Distinguish a candidate architecture from a locked implementation. The proposal requires comparisons, not automatic selection of HetGAT.
- Distinguish state estimation, short-horizon forecasting and model-based rollouts; do not use “prediction” ambiguously.
- Do not claim generalisation to arbitrary networks. The intended topology scope is edge-level outages and switching within the same network family, with held-out contingencies used for testing.
- Preserve the separation between a reusable graph-learning core and a domain-specific physics adapter.
- Treat numerical targets as evaluation criteria, not guaranteed outcomes.

## 2. RESTORE context

Critical flow networks are highly optimized for normal operation, but recovering from evolving disruptions is difficult because failures propagate through dependencies, system state may be incomplete or delayed, and outages and interventions alter network topology. RESTORE studies a topology-aware Predictor-Actor framework for fast, constraint-aware recovery. A graph-based Predictor represents system dynamics, an Actor selects recovery actions, and a safety layer filters infeasible actions. The framework is developed first in energy and later tested in supply chains to determine which principles transfer across capacity-constrained flow networks.

RESTORE is a 48-month industrial PhD project between **DTAS** and the **M4S group at the University of Antwerp**. Mario Real Enrique is the PhD researcher. Academic direction is provided by Prof. Peter Hellinckx and Dr. Renzo Massobrio. The project allocates approximately 70% of its research effort to energy and 30% to supply chains. Energy comes first because it offers mature open benchmarks, standard simulators and explicit physical constraints; this ordering does not imply that logistics is less important.

## 3. Position of WP2 in the project

RESTORE follows a sequential validation strategy:

1. WP1 builds the energy simulator, recovery baselines and HILP scenarios.
2. **WP2 builds and validates the Predictor/world model.**
3. WP3 trains risk-aware recovery policies using the validated environment and Predictor.
4. WP4 evaluates the integrated energy framework at larger scale.
5. WP5 separates the reusable core from domain adapters and constructs the supply-chain environment.
6. WP6 tests cross-domain transfer and its limits.

WP2 consumes primarily:

- **D1.1:** the high-fidelity OpenDSS/pandapower energy environment;
- **D1.3:** the curated HILP disruption scenario dataset;
- the graph-representation variants and physical constraints defined in WP1.

WP2 produces:

- **D2.1**, reused in WP3 and WP5 as the world-model core;
- **D2.2**, the evidence used to decide whether predictive fidelity is sufficient for control research;
- **D2.3**, the first committed peer-reviewed paper.

## 4. Project questions and objectives relevant to WP2

WP2 primarily addresses:

- **Q1:** generalisation under contingency-driven topology changes;
- **Q2:** representation of heterogeneous asset roles and constraints;
- **Q5:** physics-consistent estimation as a foundation for safe decisions.

The “Q2, Q1” in the WP title refers to these project research questions, not calendar quarters.

Relevant innovation objectives are:

- **O1, initial:** maintain a domain-agnostic learning core separated from domain physics and constraint adapters;
- **O3:** target short-horizon predictive performance such as NRMSE <=0.10 while maintaining <=1% feasibility violations;
- **O7:** design the graph architecture so its later scaling properties can be measured.

## 5. WP2 authoritative specification

### 5.1 Identity and timing

**Title:** WP2 - World Modelling and Prediction (Q2, Q1)  
**Formal duration:** M12-M24  
**Formal calendar mapping:** approximately July 2027-July 2028  
**Domain:** Energy

The proposal Gantt is quarter-granular and schedules preparatory work in the quarter containing M12:

| Task | Gantt timing | Calendar mapping |
|---|---:|---|
| T2.1 STHGNN architecture and ablation analysis | Q4-Q6 | May 2027-Jan 2028 |
| T2.2 Physics-informed training | Q6-Q8 | Nov 2027-Jul 2028 |
| T2.3 Predictive generalisation | Q7-Q8 | Feb-Jul 2028 |

The month range is the formal WP duration; the quarter bars are the operational planning resolution in the proposal.

### 5.2 Goal

Test and evaluate a predictive world model for disrupted power systems using a physics-consistent spatio-temporal heterogeneous graph neural network (STHGNN) capable of representing heterogeneous components, evolving topology and operational constraints. The model forms the Predictor component and produces short-horizon estimates of variables such as bus voltages, line flows and supplied load for the recovery research in WP3.

### 5.3 Research question

Can predictive world models for heterogeneous infrastructure networks remain both accurate under disruption and consistent with the physical laws governing system operation?

### 5.4 Challenge

Translate physical constraints, disruption dynamics and changing topology into a predictive learning architecture while maintaining accuracy and physical feasibility under stressed and previously unseen conditions.

### 5.5 Intended contribution

Develop and evaluate a physics-informed STHGNN world model; quantify how representation choices and embedded physical constraints affect predictive reliability; and establish principles for physics-consistent predictive modelling that can support later recovery-control research.

## 6. WP2 tasks

### T2.1 - STHGNN architecture and ablation analysis

**Objective mapping:** O1 initial and O7.

Design and compare candidate architectures for heterogeneous grids:

- a HetGAT-style STHGNN;
- a homogeneous ST-GNN;
- an R-GCN-based alternative.

Use systematic ablations to measure the effect of:

- node-type granularity;
- relation-specific modelling;
- node and edge encodings;
- representation of changing edge availability;
- homogeneous versus heterogeneous message passing.

Evaluate predictive accuracy, stability and generalisation under disruption. Maintain a strict separation between a domain-agnostic graph-learning core and the energy physics adapter so cross-domain transfer can later be tested without redesigning the core.

### T2.2 - Physics-informed training

**Objective mapping:** O3.

Integrate physics-informed objectives that promote Kirchhoff-consistent forecasts and reduce infeasible predictions. The proposal allows:

- soft physics-informed loss terms;
- simple projection or constraint-enforcement mechanisms;
- controlled comparisons with and without physics terms.

The experiments must quantify the effect on predictive error and physical-feasibility violations, particularly under stress and unseen conditions. Statistical plausibility without power-system feasibility is not sufficient.

### T2.3 - Predictive generalisation under disruption

**Objective mapping:** O3; supports O7.

Evaluate short-horizon prediction under:

- unseen operating perturbations;
- evolving edge status and topology;
- compound contingencies, including N-2 failures;
- stressed operating points not represented identically in training.

Use both predictive-accuracy metrics and physical-feasibility indicators to determine whether the model is reliable enough to support WP3.

## 7. WP2 deliverables

### D2.1 - Physics-informed STHGNN world model

A versioned and reproducible implementation of the selected graph-learning core and energy physics adapter, including the input/output schema, topology representation, trained parameters and inference interface.

### D2.2 - Quantitative evaluation under disruption

A controlled comparison of candidate architectures and physics mechanisms covering predictive accuracy, physical consistency, robustness to held-out disruptions and relevant computational costs.

### D2.3 - First peer-reviewed paper

A paper focused on world modelling. Its scientific value should come from the interaction among heterogeneous representation, physics consistency, changing topology and disruption generalisation, not merely from applying a standard GNN to a power-system dataset.

## 8. Predictor inputs, outputs and experimental objects

The final schema remains an implementation decision, but WP2 must explicitly define:

| Element | WP2 interpretation |
|---|---|
| Graph | Current nodes, typed relations, electrical attributes and edge availability/topology |
| Historical input | A documented observation window of network state and exogenous variables |
| Candidate action input | Included only if the chosen transition model predicts action-conditioned consequences; this must not be assumed implicitly |
| Prediction horizon | One or more short horizons, defined in physical time and simulator steps |
| Primary targets | Bus voltages, line flows or loading, supplied load and other state variables justified by WP3 needs |
| Feasibility labels | Kirchhoff consistency, nodal balance residuals, voltage/thermal limits and simulator convergence |
| Generalisation unit | Held-out perturbations and edge-level contingencies within the same network family |
| Ground truth | D1.1 high-fidelity simulator trajectories from D1.3 scenarios |

## 9. Working clarification: training and inference roles

**Status: post-proposal working clarification.**

The Predictor is pretrained in WP2 and treated as fixed while training the Actor in WP3. During Actor training, it can support imagined action consequences or controlled rollouts, with periodic grounding against the high-fidelity simulator.

During deployment or policy evaluation, do **not** assume a full multi-step world-model rollout at every decision:

- with a complete and reliable observed state, the Actor can act directly on the current state;
- with incomplete, noisy or delayed observations, the Predictor can estimate the current state before the Actor acts;
- optional short-horizon checks of candidate actions may be studied, but are not automatic;
- the next real state comes from new observations, not from treating a prediction as ground truth.

The run-time pipeline is therefore best described as: **observed or estimated current state -> Actor policy -> proposed action -> safety layer**.

## 10. Evaluation and success criteria

The project-level O3 target is:

- predictive error such as **NRMSE <=0.10**;
- **<=1% feasibility-condition violations**.

These targets require operational definitions: which outputs are normalized, how metrics are aggregated, what constitutes a violation and which scenarios are included. WP2 should also report:

- per-variable and per-horizon error;
- error by disruption severity and contingency family;
- feasibility-residual distributions, not only averages;
- calibration or uncertainty information if an uncertainty model is used;
- inference latency and memory cost as inputs to WP4;
- failure and non-convergence cases.

Generalisation claims must be limited to the tested distribution. Edge outages and switching within the same network family are in scope; arbitrary unseen network families are not presumed.

## 11. Reproducibility requirements

WP2 must preserve:

- exact D1 dataset version and split identifiers;
- preprocessing, normalization and missing-data procedures;
- graph-construction and topology-update code;
- model configuration, parameter count and initialization;
- training seeds, optimizer, schedule and stopping rule;
- physics-loss equations, weights and projection settings;
- compute hardware and training/inference times;
- checkpoint-selection criteria;
- all ablation configurations;
- scenario-level predictions, feasibility residuals and aggregate reports.

Validation/test splits should prevent leakage across near-duplicate contingencies and operating conditions. Model selection must not use the final held-out topology-change test set.

## 12. Proposal risks relevant to WP2

### R1 - Information asymmetry

Heterogeneous node dynamics may destabilize training or reduce transfer across component types. The proposal mitigation is curriculum learning: begin with simplified homogeneous graphs and progressively introduce node and edge heterogeneity.

### R2 - World-model fidelity and model bias

The WP3 agent could exploit systematic errors in the world model. The mitigation is hybrid fine-tuning with periodic ground-truth checks against OpenDSS/pandapower and retraining on discovered failure cases.

### R5 - Lack of client network data

WP2 is not dependent on proprietary utility data. Primary validation uses the open IEEE benchmark environment with domain randomization. Industrial data may provide complementary validation if available.

## 13. Open WP2 design decisions

1. Exact graph representation and heterogeneity granularity.
2. State-estimation target, transition-model target or both.
3. Observation window and prediction horizon.
4. Whether actions condition the transition model.
5. Exact target variables and normalization used for NRMSE.
6. Soft physics losses, hard projection or a staged combination.
7. Constraint equations included and their weights or tolerances.
8. Treatment of missing, noisy and delayed measurements.
9. Deterministic versus probabilistic predictions and uncertainty calibration.
10. Dynamic-topology encoding and batching of graphs with different edge status.
11. Definition of held-out topology generalisation and N-2 test families.
12. Ground-truth-check frequency and model-bias correction procedure.
13. Reliability gate for handing D2.1 to WP3.

No future answer should present one of these choices as approved unless it has been explicitly decided.

## 14. Practical WP2 completion gate

A defensible working completion gate is:

- D2.1 can reproduce predictions from a documented checkpoint and input dataset version.
- Candidate architectures and the agreed ablations are evaluated on identical splits.
- Physics-informed variants are compared against non-physics equivalents.
- Results include unseen perturbations, held-out edge-level topology changes and compound contingencies.
- Predictive error and feasibility are both reported, including failure cases.
- The selected model meets the agreed reliability gate or its limitations are explicitly documented before WP3 uses it.
- The graph core and physics adapter are separable at the interface level.
- D2.3 is submitted or ready for submission with reproducible evidence.

These checks operationalize the proposal; they are not additional VLAIO commitments.

## 15. Literature-review lanes

1. Spatio-temporal GNNs for power-system dynamics and state estimation.
2. Heterogeneous graph attention, relational GNNs and type granularity.
3. Dynamic-graph learning under edge failures and switching.
4. Physics-informed losses, equality-constraint projection and differentiable power flow.
5. Model-based RL world models and model-bias control.
6. Partial observability, noisy SCADA measurements and learned state estimation.
7. Out-of-distribution and contingency generalisation protocols.
8. Predictive uncertainty and calibration in safety-critical forecasting.

Each paper note should identify the concrete WP2 decision it informs.

## 16. WP2-relevant proposal references

1. M. M. Bronstein et al., “Geometric Deep Learning: Grids, Groups, Graphs, Geodesics, and Gauges,” 2021. arXiv:2104.13478.
2. S. Talebi and K. Zhou, “Graph Neural Networks for Efficient AC Power Flow Prediction in Power Grids,” 2025. arXiv:2502.05702.
3. Q. H. Ngo et al., “Physics-informed graphical neural network for power system state estimation,” *Applied Energy*, 358, 122602, 2024.
4. K. Bhaila and X. Wu, “Cascading Failure Prediction in Power Grid Using Node and Edge Attributed Graph Neural Networks,” *IJCNN*, 2024.
5. Z. Hu et al., “Heterogeneous Graph Transformer,” 2020. arXiv:2003.01332.
6. X. Wang et al., “Heterogeneous Graph Attention Network,” 2019. arXiv:1903.07293.
7. M. Schlichtkrull et al., “Modeling Relational Data with Graph Convolutional Networks,” 2017. arXiv:1703.06103.
8. P. Dogoulis, K. Tit and M. Cordy, “KCLNet: Physics-Informed Power Flow Prediction via Constraints Projections,” 2025. arXiv:2506.12902.
9. H.-F. Zhang et al., “Physics-informed line graph neural network for power flow calculation,” *Chaos*, 34(11), 113123, 2024.

## 17. Primary provenance

Binding content is derived from the submitted **RESTORE - RESilient Topology Optimization for REcovery of Networks, Application for Baekeland Mandates, Call March 2026**, especially the project rationale and architecture on pp. 2-8, WP2 on pp. 9-10, the Gantt and risk analysis on pp. 13-14, and partner context on pp. 20-21. Training/inference-role clarifications and the limited topology-generalisation scope are post-submission working decisions.
