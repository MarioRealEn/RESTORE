# RESTORE - WP4 Project Context and Working Specification

**Project:** RESTORE - RESilient Topology Optimization for REcovery of Networks  
**Programme:** VLAIO Baekeland Mandate  
**WP covered:** WP4 - Large-Scale Energy Validation & Scalability  
**Domain:** Energy systems  
**Project start:** 1 August 2026  
**Formal WP4 period:** M30-M42, approximately January 2029-January 2030  
**Last updated:** 24 August 2026

## 1. Purpose and source hierarchy

This document is the main context source for WP4. It combines proposal commitments, current project facts and labelled working clarifications.

When supporting WP4:

- Treat WP4 as validation of the integrated WP2-WP3 framework, not as an invitation to redesign the architecture without evidence.
- Report speed and quality jointly. A latency result without recovery quality and feasibility is not success.
- Use fair, explicit compute budgets and time-to-quality comparisons against optimization baselines.
- Treat the 25% RTO reduction as a hypothesis to test, not a promised result.
- Keep industrial data optional. Open IEEE test systems are the primary evidence base.
- Do not broaden topology generalisation to unrelated networks; edge-level contingencies within defined network families are the primary claim.
- Frame operational relevance as offline or human-in-the-loop decision support unless later validation justifies more.

## 2. RESTORE context

RESTORE addresses the resilience gap between networks optimized for normal operation and the difficulty of choosing fast, feasible recovery actions when disruptions cascade and topology changes. Its Predictor-Actor architecture combines a physics-informed graph world model, a risk-aware decentralized controller and an action-masking safety layer. The methodology is developed in energy and later tested in supply chains.

The 48-month Baekeland project is conducted by DTAS with the M4S group at the University of Antwerp. Mario Real Enrique is the PhD researcher. Energy accounts for roughly 70% of the research effort because of its mature benchmarks, simulators and explicit constraints.

## 3. Position of WP4

WP4 is the principal **large-scale, end-to-end energy validation** package. It integrates:

- D1.1-D1.3: environment, baselines and HILP scenarios;
- D2.1-D2.2: Predictor and predictive validation;
- D3.1-D3.2: risk-aware control framework and recovery evaluation.

WP4 tests whether the combined approach remains useful as network size and complexity increase. Its outputs provide the energy-side evidence needed for cross-domain comparison in WP5-WP6.

## 4. Project objectives relevant to WP4

- **O3:** predictive fidelity and feasibility under disruption.
- **O4:** near-real-time decisions under a single-machine compute budget, targeting <100 ms average decision latency and at least x10 faster decisions within a 5% reference-quality margin.
- **O5:** topology-aware policies, with a project goal of 20-30% RTO reduction and a WP4 challenge of >=25% against automated heuristic recovery.
- **O7:** near-linear latency scaling with graph size, R-squared >=0.90, and p95 inference latency <=300 ms on the IEEE 118-bus system.

These are evaluation targets, not guaranteed achievements.

## 5. WP4 authoritative specification

### 5.1 Identity and timing

**Title:** WP4 - Large-Scale Energy Validation & Scalability (Q3)  
**Formal duration:** M30-M42  
**Formal calendar mapping:** approximately January 2029-January 2030  
**Domain:** Energy

The “Q3” in the title refers to project research question 3 on computational acceleration, not calendar quarter 3.

The proposal Gantt schedules:

| Task | Gantt timing | Calendar mapping |
|---|---:|---|
| T4.1 Scalability stress tests | Q10-Q14 | Nov 2028-Jan 2030 |
| T4.2 25% RTO challenge | Q13-Q14 | Aug 2029-Jan 2030 |

Quarter bars are coarse and include the quarters containing the formal boundary months.

### 5.2 Goal

Evaluate the scalability and operational relevance of the WP2-WP3 framework as network size and complexity increase.

### 5.3 Research question

Does the STHGNN and MARL framework maintain recovery performance and near-real-time decision capability as network size and complexity increase?

### 5.4 Challenge

Ensure that learning-based prediction and control remain effective, physically credible and computationally tractable at larger scale.

### 5.5 Intended contribution

Conduct systematic energy-system scalability benchmarks covering recovery performance, predictive fidelity and decision latency across increasingly large power networks.

## 6. WP4 tasks

### T4.1 - Scalability stress tests

**Objective mapping:** O4 and O7.

Benchmark the integrated STHGNN-MARL framework against MILP optimization baselines on IEEE bus systems. Evaluate:

- network-size scaling;
- recovery effectiveness;
- predictive fidelity;
- average and tail decision latency;
- constraint compliance;
- failure and timeout behaviour.

Formal success criteria are:

- near-linear scaling of latency with network size;
- <=100 ms average decision latency;
- p95 latency <=300 ms;
- recovery performance comparable to or better than optimization baselines.

O7 operationalizes near-linear scaling as **R-squared >=0.90** and explicitly requires the p95 target on the **IEEE 118-bus system**.

If anonymized or aggregated operator-derived instances become available, they may complement the open benchmarks. They are not a dependency and must not replace the reproducible IEEE suite.

### T4.2 - The 25% RTO challenge

**Objective mapping:** O5.

Under controlled HILP restoration scenarios, test whether coordinated MARL recovery achieves **>=25% RTO reduction** versus automated heuristic recovery. Analyse which coordination mechanisms produce, limit or reverse the gain.

The test must preserve safety and report other outcomes such as unserved energy and violations. A lower RTO achieved through unacceptable constraint violations is not a valid success.

## 7. WP4 deliverables

### D4.1 - Benchmarking and scalability report

A reproducible report and artifact set comparing the integrated framework and optimization/recovery baselines across the selected IEEE scaling suite.

### D4.2 - Validation of RTO and latency targets

Quantitative evidence for or against the formal recovery and latency targets, including confidence intervals, failure cases, sensitivity analyses and explicit explanations where targets are not met.

### D4.3 - Integrative peer-reviewed paper

An end-to-end validation paper. Its novelty should be framed as integrated, constraint-aware recovery plus scalability and comparative evidence, not as MARL or GNN novelty in isolation.

## 8. End-to-end evaluation pipeline

WP4 must distinguish training and inference clearly.

### Training and preparation

- WP2 Predictor is pretrained and validated.
- WP3 Actor is trained with the fixed world model and/or high-fidelity simulator according to the recorded protocol.
- Policies, safety rules and baseline configurations are frozen before final test evaluation.

### Inference and validation

- the current system state comes from observations or is estimated if incomplete;
- the Actor proposes an action;
- the safety layer removes infeasible actions;
- the high-fidelity simulator applies the action and generates the next state;
- metrics are accumulated over the recovery trajectory.

Do not assume that the Predictor replaces real next-state observation through an unrestricted multi-step rollout during evaluation.

## 9. Scaling and comparison dimensions

The exact experimental grid remains to be decided, but WP4 should explicitly control:

| Dimension | Examples of what must be recorded |
|---|---|
| Network scale | Nodes/buses, edges, controllable assets and agents |
| Topology complexity | Density, relation types, outage pattern and islanding |
| Disruption severity | Initiating contingency, compound failures and operating stress |
| Decision complexity | Action count, branching and continuous/discrete dimensions |
| Compute budget | Hardware, threads, accelerators, warm starts and time limits |
| Baseline quality | Optimality gap, timeout status and feasibility verification |
| Learned-method latency | State processing, model/policy inference, masking and total decision time |
| Recovery quality | RTO, unserved energy, service restored, violations and tail loss |

The proposal does not specify every IEEE case in the suite. The IEEE 118-bus case is mandatory for the p95 target; the remaining cases are an open design choice.

## 10. Fair time-to-quality benchmarking

WP4 should not compare an unconstrained neural inference call with a fully validated optimizer solve without documenting what each timing includes. A fair protocol should:

- use the same initial states, actions and constraints;
- define whether preprocessing and feasibility checks count toward latency;
- report cold and warm behavior when both matter;
- give optimization solvers explicit time limits and optimality gaps;
- verify the physical feasibility of every returned action;
- report time-to-quality curves rather than a single runtime ratio;
- separate infeasible, timed-out and failed episodes from valid results;
- preserve the single-machine compute assumption for formal O4 claims.

The project-level x10 speed target applies within a 5% reference-quality margin. The reference-quality metric and aggregation must be predefined.

## 11. Reproducibility requirements

Preserve:

- network cases and every transformation applied;
- scenario identifiers and severity strata;
- Predictor, Actor and safety-layer versions;
- baseline formulations, solvers and tolerances;
- hardware, software, parallelism and warm-start settings;
- timing boundaries and measurement method;
- all random seeds;
- per-episode latency, quality, violations and solver status;
- statistical analysis and exclusion rules;
- operator-derived data provenance and anonymization if such data are used.

Final target tests should be separated from tuning experiments.

## 12. Proposal risks relevant to WP4

### R2 - Model bias

Predictor errors can lead to policies that exploit the learned model. Ground final evaluation in the high-fidelity simulator and report discrepancies by severity and horizon.

### R3 - Non-stationarity and scaling instability

More agents increase training variance and policy-space complexity. Stabilization may include phased updates, entropy regularization and controlled rollout horizons.

### R4 - Centralized-critic dimensionality

Fixed concatenation scales poorly. Graph aggregation or attention-based critics can provide fixed-size, topology-aware representations, but must themselves be benchmarked.

### R5 - Lack of client data

Primary validation remains on open IEEE systems with domain randomization. Industrial cases are complementary.

## 13. Working clarification: scope of topology generalisation

The central claim is robustness to edge-level outages and switching within defined power-system families, including held-out contingency patterns. WP4 does not need to claim zero-shot generalisation to completely unrelated network families.

The current graph, edge status, capacities, masks and candidate actions should be visible to topology-aware components. Evaluation must distinguish:

- larger graphs drawn from the defined scaling suite;
- unseen edge contingencies on known cases;
- new operating points;
- genuinely different network families.

Results in one category must not be reported as evidence for all categories.

## 14. Open WP4 design decisions

1. Exact IEEE scaling suite beyond the required 118-bus case.
2. Whether models are retrained, fine-tuned or transferred across sizes.
3. Definition of graph-size variable used in the R-squared scaling regression.
4. Single-machine hardware and allowed accelerator use.
5. End-to-end latency boundary and warm-up protocol.
6. Reference-quality metric for the x10-within-5% target.
7. MILP formulation, time limits and optimality-gap policy.
8. Exact automated heuristic used in the 25% RTO comparison.
9. RTO threshold and stability window.
10. Statistical test, number of seeds and HILP sample size.
11. Treatment of failed, infeasible and timed-out episodes.
12. Whether and how operator-derived instances are included.

## 15. Practical WP4 completion gate

- The integrated framework runs without interface changes across the agreed energy scaling suite.
- Predictor fidelity, recovery quality, safety and latency are measured together.
- MILP and heuristic baselines use common scenarios and documented compute budgets.
- Average and p95 latency are reported, including the IEEE 118-bus target.
- Near-linear scaling is evaluated with the predefined graph-size variable.
- The 25% RTO hypothesis is tested with uncertainty intervals and safety checks.
- Failure modes and unmet targets are analysed rather than omitted.
- D4.1-D4.2 are reproducible from scenario-level data.
- D4.3 is submitted or ready for submission.

## 16. Publication and valorisation framing

WP4 is the strongest energy-domain integration paper, but claims should remain narrow:

- the contribution is integration plus scalability and end-to-end validation;
- performance is established only for the tested simulators, networks and contingencies;
- the tool is decision support, first for offline stress testing and human-in-the-loop evaluation;
- it is not an autonomous replacement for system operators or protection and balancing functions;
- later productization is selective and conditional on validation.

## 17. Literature-review lanes

1. Scaling laws and complexity of GNN inference.
2. Large-scale MARL and graph/attention critics.
3. Real-time and time-to-quality benchmarking.
4. SCOPF/MILP solver scaling and optimality gaps.
5. IEEE power-system test-case suites and comparability.
6. Power-system restoration metrics and RTO definitions.
7. Statistical evaluation of HILP recovery policies.
8. Sim-to-real and operator-in-the-loop validation.

## 18. WP4-relevant proposal references

1. R. D. Christie, “Power Systems Test Case Archive,” 1993.
2. D. Casini, “To MILP or not to MILP? On AI techniques for the design and optimization of real-time systems,” *Real-Time Systems*, 2025.
3. A. Velloso and P. Van Hentenryck, “Combining Deep Learning and Optimization for Security-Constrained Optimal Power Flow,” 2020. arXiv:2007.07002.
4. M. Bazrafshan, K. Baker and J. Mohammadi, “Computationally Efficient Solutions for Large-Scale Security-Constrained Optimal Power Flow,” 2020. arXiv:2006.00585.
5. M. Jin, “Reinforcement Learning Meets the Power Grid: A Contemporary Survey with Emphasis on Safety and Multi-agent Challenges,” 2025.

## 19. Primary provenance

Binding content is derived from the submitted RESTORE Baekeland proposal, especially O3-O7 on p. 3, the project architecture on pp. 5-8, WP4 on pp. 10-11, and the Gantt/risk analysis on pp. 13-14. The limited topology scope, inference clarification and cautious decision-support/productization framing are post-submission working decisions.
