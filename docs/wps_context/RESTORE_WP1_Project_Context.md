# RESTORE - WP1 Project Context and Working Specification

**Project:** RESTORE - RESilient Topology Optimization for REcovery of Networks  
**Programme:** VLAIO Baekeland Mandate  
**WP covered:** WP1 - Foundations, Data & Baselines  
**WP1 domain:** Energy systems  
**Project start:** 1 August 2026  
**WP1 period:** M1-M12, August 2026-July 2027  
**Last updated:** 19 August 2026

## 1. Purpose and source hierarchy

This document is the main context source for a ChatGPT Project supporting WP1 of RESTORE. It combines:

1. **Binding proposal content:** commitments stated in the submitted RESTORE Baekeland proposal. Treat these as authoritative unless Mario explicitly changes them.
2. **Current project context:** post-submission facts, especially the confirmed start date of 1 August 2026.
3. **Working research directions:** ideas discussed after submission. These are explicitly labelled and must not be presented as formal VLAIO commitments.

When answering questions or proposing work:

- Clearly distinguish proposal commitments from recommendations and open design choices.
- Do not invent numerical WP1 success criteria. The proposal defines WP1 outputs and metrics, but most numerical performance targets belong to later WPs.
- Keep topology central to the problem formulation. RESTORE is not generic AI for operations; it studies recovery in graph-structured networks whose topology may change during disruption and intervention.
- Do not collapse WP1 into model training. WP1 builds the simulator, scenarios, baselines and evaluation protocol on which later learning work depends.
- Do not claim that industrial data are required for WP1. Open, high-fidelity benchmark systems are the primary validation basis; industrial data are complementary if they become available.
- Treat exact implementation choices identified as **open decisions** as unresolved until Mario or the supervisory team decides them.

## 2. RESTORE in one paragraph

Critical flow networks such as power grids and supply chains are usually optimized for normal operation, but cascading disruptions alter both system state and network topology. Operators must then decide which feasible interventions to take, and in what sequence, under severe time, information and safety constraints. Conventional optimization and rule-based workflows remain essential, but can require repeated re-solving or simplifying decompositions as the disruption evolves. RESTORE investigates a modular, topology-aware Predictor-Actor framework: a graph-based world model represents or forecasts the evolving network state, a decision layer selects recovery interventions, and a safety layer blocks physically or operationally infeasible actions. The research is developed primarily in power systems and later tested in supply chains to determine which recovery principles generalize across capacity-constrained flow networks.

## 3. Project identity, partners and positioning

- **Industrial applicant and employer:** DTAS, a Flemish applied research and consulting company in Antwerp specializing in data-driven decision support and optimization for complex infrastructure systems.
- **Academic partner:** M4S (Modelling for Sustainability), University of Antwerp.
- **PhD researcher:** Mario Real Enrique, employed full-time by DTAS.
- **Academic direction:** Prof. Peter Hellinckx and Dr. Renzo Massobrio.
- **Industrial scientific support named in the proposal:** Dr. Marco Di Gennaro and Dr. Sara Ghane.
- **Working model:** a hybrid academic-industrial environment, typically three days per week at DTAS and two days at M4S.
- **Project duration:** 48 months.
- **Domain balance:** approximately 70% of the research effort in energy and 30% in supply chains.
- **Valorisation direction:** transferable algorithms, simulation frameworks and decision-support capabilities for disruption analysis, resilience stress-testing and recovery planning in Flemish infrastructure and logistics.

The power-system domain is used first because it offers strong physical constraints, mature simulation tools and established benchmark networks. Supply chains form the secondary domain for testing whether the modelling and recovery principles transfer to another capacity-constrained flow-network setting with different operational semantics.

## 4. The resilience gap

RESTORE defines the **resilience gap** as the mismatch between infrastructure optimized for efficient, stable operation and the limited ability of traditional optimization and rule-based control workflows to support rapid, coordinated recovery when failures propagate through network dependencies. The operational problem is not only to detect a disruption, but to choose a feasible sequence of reconfiguration and control actions that contains propagation and restores stable service.

RESTORE therefore shifts the focus from passive vulnerability analysis toward active control of disruption propagation. Topology matters because outages and switching actions change connectivity, redistribute flows and alter the feasible recovery set.

## 5. Project-level research questions

The submitted proposal defines five research questions:

1. **Topology change and generalization:** How can graph-based models and decision methods generalize under contingency-driven topology changes without extensive recalibration?
2. **Heterogeneity:** How can different asset types, roles and constraints be represented and exploited to reduce information asymmetry and improve state estimation and decision quality?
3. **Computational acceleration:** Can graph-based models accelerate traditional solvers such as Newton-Raphson and mixed-integer programming to support real-time reconfiguration and scalable decision support?
4. **Cross-domain validation:** Can one framework be validated in voltage-stability-oriented energy recovery and service-level-oriented supply-chain recovery?
5. **Safety and tail risk:** How can safety and stability be ensured when decisions rely on physics-consistent state estimation and are explicitly optimized to mitigate high-impact, low-probability tail events?

The “Q2” in the WP1 title refers to the second research question above, not calendar quarter 2.

## 6. Project architecture and sequence

RESTORE uses a sequential validation strategy:

1. **WP1:** build the energy simulation environment, recovery baselines and HILP scenario dataset.
2. **WP2:** develop and validate the physics-informed spatio-temporal heterogeneous graph world model.
3. **WP3:** develop risk-aware, decentralized multi-agent recovery control and the safety layer.
4. **WP4:** validate the integrated energy framework at larger scale.
5. **WP5:** separate the domain-agnostic core from domain-specific adapters and build the supply-chain environment.
6. **WP6:** quantify cross-domain transfer and its limits.

WP1 is foundational: D1.3 supplies disruption data to WP2, D1.2 supplies benchmark recovery strategies to WP3, and D1.1 remains the high-fidelity ground-truth environment for training, comparison and later validation.

Important scope clarification: **WP1 does not build the learned Predictor or the MARL Actor.** Its simulator produces ground-truth states and trajectories. The precise run-time role of the later Predictor - for example, state estimation under incomplete observations, short-horizon forecasting, or model-based rollouts - must be stated explicitly in later work rather than assumed during WP1.

## 7. WP1 authoritative specification

### 7.1 Identity and timing

**Title:** WP1 - Foundations, Data & Baselines (Q2)  
**Duration:** M1-M12  
**Calendar dates:** 1 August 2026-31 July 2027  
**Domain:** Energy

Gantt timing:

| Task | Proposal timing | Calendar mapping |
|---|---:|---|
| T1.1 Heterogeneous environment design | M1-M6 | Aug 2026-Jan 2027 |
| T1.2 Baseline definition | M4-M12 | Nov 2026-Jul 2027 |
| T1.3 HILP scenario generation | M7-M12 | Feb-Jul 2027 |

### 7.2 Goal

Establish a controlled experimental environment for analysing disruption propagation and recovery dynamics in power systems, and define reference baselines for later modelling and control research. The testbed must support scientifically grounded study of cascading failures and recovery strategies while emphasizing structural properties that remain relevant as power systems evolve.

### 7.3 WP1 research question

How do different representations of heterogeneous infrastructure networks affect the ability of graph-based models to represent disruption propagation and support recovery decision-making under operational constraints, particularly under HILP disruption scenarios?

### 7.4 Challenge

Represent a heterogeneous power system without losing its physical and operational semantics, while generating realistic disruption scenarios. The resulting benchmark must remain computationally tractable and provide credible recovery baselines and experimental conditions that reflect real infrastructure operations.

### 7.5 Intended contribution

Develop a heterogeneous simulation and benchmarking environment for power-system disruption propagation and recovery, including reproducible HILP scenario datasets and evaluation protocols. WP1 must establish quantitative reference points for later predictive and control methods and create an experimental structure that can later be adapted to other network domains.

## 8. WP1 tasks

### T1.1 - Heterogeneous environment design

**Objective mapping:** O2; supports O3 and O7.

Build a simulation environment based on the **IEEE 24-bus Reliability Test System (RTS)** using **OpenDSS** and **pandapower**. It must represent:

- AC power flow;
- thermal and voltage limits;
- generator operating constraints;
- topology switching actions;
- explicit heterogeneous roles, including generators, substations or buses, loads and storage where represented.

The task must compare alternative abstractions of heterogeneity, including:

- typing granularity;
- node encodings;
- edge encodings;
- the resulting suitability for later graph-based learning.

The comparison is not merely cosmetic. It should determine which representation best preserves power-system meaning while remaining usable by the later graph-learning core.

**Required output:** D1.1, the energy simulation environment.

### T1.2 - Baseline definition

**Objective mapping:** O2 and O5.

Define, implement and benchmark reference recovery strategies:

- MILP-based security-constrained optimal power flow (SCOPF), using Gurobi or CPLEX;
- rule-based remedial action schemes;
- heuristic load shedding.

Compare these strategies using:

- Recovery Time Objective (RTO);
- unserved energy;
- constraint violations;
- runtime or decision latency.

The baseline study must also document the trade-off among computational complexity, decision latency and recovery effectiveness. These results form the yardstick against which later learning-based methods are judged.

**Required output:** D1.2, the baseline recovery strategies and benchmarking framework.

### T1.3 - HILP scenario generation

**Objective mapping:** O5 and O6.

Construct families of HILP scenarios by combining:

1. **Stochastic operating perturbations:** load variability and renewable-generation fluctuations.
2. **Structural contingencies:** line outages and generator outages.

Simulate cascading behaviour through iterative state re-evaluation:

1. apply the initiating perturbation or contingency;
2. solve or update the physical network state;
3. detect thermal-limit violations and voltage infeasibility;
4. trigger subsequent topology changes according to the cascade model;
5. repeat until the system stabilizes, recovers or reaches a terminal failure condition.

Scenario sampling must cover different disruption severities and recovery difficulties. Tail-oriented quantities such as unserved energy and restoration time are used to identify and stratify HILP cases.

The resulting dataset must support later evaluation of:

- state-prediction accuracy;
- recovery performance;
- constraint compliance;
- tail-risk behaviour.

**Required output:** D1.3, the curated HILP disruption scenario dataset.

## 9. Required WP1 deliverables

### D1.1 - Energy simulation environment

A reproducible IEEE RTS-24-based power-system environment implementing the agreed physical model, constraints, topology changes, actions, observations and episode termination logic.

### D1.2 - Baseline recovery strategies and benchmarking framework

Executable reference strategies plus a common evaluation protocol that ensures later methods are compared on the same scenarios, constraints, compute assumptions and metrics.

### D1.3 - Curated HILP disruption scenario dataset

A versioned dataset of reproducible disruption and cascade trajectories, with scenario metadata sufficient to group cases by initiating event, operating condition, topology, severity, difficulty and tail-risk characteristics.

The proposal does **not** promise a peer-reviewed paper as a formal WP1 deliverable. The first committed paper is D2.3 in WP2, on world modelling.

## 10. Experimental objects WP1 must define

The precise schema is an implementation decision, but the environment must make the following concepts explicit.

| Element | Energy-domain interpretation |
|---|---|
| Nodes | Buses or substations and attached heterogeneous assets such as generators, loads and storage; the exact asset-versus-bus representation is part of T1.1 |
| Edges | Transmission lines, transformers and switchable connections, with electrical and operational attributes |
| State | Topology, bus voltages, power injections, generator output, line flows or loading, supplied load, constraint status, storage state if present, and relevant exogenous conditions |
| Disturbances | Load variation, renewable fluctuation, line outage, generator outage and compound contingencies |
| Candidate recovery actions | Topology switching, redispatch or other remedial control, and load shedding; the final action set and sequencing rules remain to be specified |
| Transition mechanism | AC power-flow re-evaluation plus cascade and protection logic after disturbances and actions |
| Potential result | Stable recovery, partial service restoration, persistent violation, further cascading outage or system collapse |
| Primary evaluation | RTO, unserved energy, violations and runtime, with severity and tail-risk descriptors |

## 11. Relationship to project-level objectives

WP1 directly establishes O2 and supplies the conditions needed to test later objectives.

| Objective | Relevance to WP1 |
|---|---|
| O1 - architectural invariance | Not tested in WP1, but representation and interfaces should avoid unnecessary coupling that would block later core-adapter separation |
| O2 - cross-domain benchmarking | Direct WP1 commitment: build the IEEE RTS-24 energy benchmark, scenario suite and evaluation protocol |
| O3 - physics-informed predictive reliability | WP1 must generate states, trajectories and feasibility labels suitable for later prediction targets; later target is NRMSE <= 0.10 with <=1% feasibility violations |
| O4 - real-time decision trade-offs | WP1 must measure runtime consistently so later policies can be tested against the <100 ms and x10-within-5% project targets |
| O5 - topology-aware recovery | WP1 defines topology-changing scenarios, recovery actions and RTO baselines needed to evaluate the later 20-30% RTO-improvement goal |
| O6 - risk-sensitive control | WP1 creates and stratifies tail events needed to test the later 15-20% CVaR-loss reduction goal at alpha = 10% |
| O7 - scalability | WP1 interfaces and metrics should be reusable on larger IEEE systems; later targets include near-linear latency scaling and p95 <=300 ms on IEEE 118-bus |

The numerical values in this table are **project-level downstream targets**, not WP1 completion criteria.

## 12. Reproducibility and benchmark requirements

The proposal commits to a reproducible environment, dataset and evaluation protocol. At minimum, WP1 work should preserve:

- simulator, solver and dependency versions;
- the canonical network case and every transformation applied to it;
- scenario-generation seeds and probability distributions;
- initial operating points and exogenous time series;
- initiating contingencies and cascade-trigger logic;
- action definitions, feasibility rules and termination conditions;
- solver configuration, tolerances, time limits and compute environment;
- metric definitions and aggregation rules;
- raw episode trajectories as well as summarized results;
- failures, infeasible cases and numerical non-convergence rather than silently discarding them.

For fair comparison, every baseline and later learning-based method should receive the same scenario definitions and be evaluated under the same physical constraints. Train, validation and test partitions for later learning should prevent leakage across near-duplicate contingencies or operating conditions.

## 13. Proposal-level risks that affect WP1

### R1 - Information asymmetry from heterogeneity

Different component types may make later graph-model training unstable or reduce generalization across assets. The proposal mitigation is curriculum learning: begin with simplified homogeneous representations and progressively introduce node and edge heterogeneity. WP1 must therefore retain both simpler and richer representation variants rather than producing only one irreversible encoding.

### R2 - World-model fidelity and model bias

This risk appears formally in WP2-WP3, but WP1 provides its mitigation infrastructure. Learned predictions and actions will later be checked periodically against the original OpenDSS or pandapower engines. D1.1 must therefore remain available as the high-fidelity reference rather than being replaced by the learned world model.

### R5 - Lack of client network data

Restricted access to real utility data could limit industrial validation. The proposal explicitly avoids making such data a dependency: primary validation uses high-fidelity open IEEE systems, complemented by domain randomization. Industrial data may extend validation if available, but lack of access must not block WP1.

## 14. Open WP1 design decisions

The submitted proposal intentionally leaves the following choices unresolved. They require explicit decisions and should be recorded in design notes or decision records:

1. **OpenDSS versus pandapower roles:** whether one is canonical and the other is used for cross-checking, or whether different functions are divided between them.
2. **RTS-24 implementation:** which public version is canonical and how its data are mapped into each simulator.
3. **AC formulation details:** balanced versus unbalanced assumptions, treatment of reactive power, protection approximations and solver tolerances.
4. **Graph representation:** bus-centric, asset-centric or heterogeneous multi-entity graph; node and relation types; dynamic-topology encoding.
5. **Storage representation:** whether and how storage is added if it is not native to the selected RTS case.
6. **Action space:** exact switchable branches, redispatch controls, load-shedding granularity, action duration and sequencing constraints.
7. **Baseline formulation:** whether “MILP-based SCOPF recovery” is single-step, multi-period or rolling-horizon; how AC feasibility is checked after optimization; and which solver is used.
8. **Cascade model:** thresholds, delays, trip logic, hidden failures, operator intervention timing and terminal conditions.
9. **HILP sampling:** probability models, compound-event construction, severity bins, sample counts and balance among rare-event classes.
10. **RTO definition:** the exact restoration threshold, stability window and treatment of partial recovery.
11. **Runtime protocol:** hardware, warm starts, preprocessing, parallelism, timeouts and what is included in measured decision time.
12. **Dataset format and split policy:** trajectory schema, versioning, storage, identifiers and leakage-resistant partitioning.

No future answer should silently settle these questions by presenting a common convention as an approved project decision.

## 15. Practical WP1 completion gate

The proposal does not state a single numeric WP1 acceptance threshold. A defensible working completion gate is therefore artifact-based:

- D1.1 reproduces a documented undisturbed RTS-24 operating point and a controlled set of disturbed trajectories.
- Physical and operational constraints are computed consistently and topology changes are traceable.
- At least the three committed baseline families run through one common interface and evaluation protocol.
- The scenario generator is reproducible and produces a documented spread of severities and recovery difficulties.
- Every published aggregate can be traced back to scenario-level records and configuration.
- The environment and dataset expose the inputs and labels needed by WP2 without redesigning the core experiment.
- The baselines and action definitions are suitable for reuse in WP3.

These are working quality checks, not additional VLAIO promises.

## 16. Working research direction: possible foundational WP1 paper

**Status: exploratory; not part of the submitted WP1 deliverables.**

Mario is considering a more fundamental paper during WP1 so that the first year can generate a scientific output even though the first formally committed paper belongs to WP2. The strongest version of this idea is not simply to claim that one architecture works in two domains. It would:

1. define the structural and dynamical conditions under which a topology-aware, graph-based recovery approach is well posed or useful;
2. derive propositions, guarantees, limitations or counterexamples from those conditions;
3. show that electric grids and supply chains satisfy the conditions, with clearly identified domain-specific adapters;
4. explain how the conditions could later be tested in additional network domains.

Candidate concepts may include capacity-constrained flow conservation, locality of interactions, topology-dependent transitions, admissible sequential interventions, partial observability and decomposability of system-level objectives. These are research hypotheses, not settled assumptions. A publishable paper would need a precise formal problem, a non-trivial theoretical result, and empirical or computational examples showing why the result matters.

This direction can complement WP1 by sharpening the representation choices and benchmark invariants, but it should not delay D1.1-D1.3.

## 17. WP1 literature-review lanes

The WP1 literature review should be organized around the decisions the work package must make:

1. IEEE RTS-24 implementations and reliability-test-system conventions.
2. AC power-flow simulation, contingency analysis and cascading-outage models.
3. Power-system restoration, remedial action schemes, SCOPF and multi-period or rolling-horizon recovery optimization.
4. Metrics for restoration, unserved energy, resilience curves and recovery time.
5. Rare-event and HILP scenario generation, importance sampling, stress testing and tail stratification.
6. Heterogeneous and topology-changing graph representations for power systems.
7. Benchmark design, reproducible simulation datasets and leakage-resistant evaluation protocols.
8. Mathematical conditions for topology-aware recovery across capacity-constrained flow networks, if the foundational-paper direction is pursued.

Each paper note should record not only its method and results, but the concrete WP1 decision or implementation choice it informs.

## 18. WP1-relevant references from the submitted proposal

The following references are the proposal’s direct starting points for WP1; they are not a complete literature review.

1. C. Grigg, “The IEEE Reliability Test System: 1996,” *Proceedings of the IEEE Winter Power Meeting*, 1996.
2. R. D. Christie, “Power Systems Test Case Archive,” 1993.
3. R. C. Dugan and D. Montenegro, *The Open Distribution System Simulator (OpenDSS) Reference Guide*, 2020.
4. L. Thurner et al., “pandapower - An Open-Source Python Tool for Convenient Modeling, Analysis, and Optimization of Electric Power Systems,” *IEEE Transactions on Power Systems*, 33(6), 6510-6521, 2018. DOI: 10.1109/TPWRS.2018.2829021.
5. A. Velloso and P. Van Hentenryck, “Combining Deep Learning and Optimization for Security-Constrained Optimal Power Flow,” 2020. arXiv:2007.07002.
6. M. Bazrafshan, K. Baker and J. Mohammadi, “Computationally Efficient Solutions for Large-Scale Security-Constrained Optimal Power Flow,” 2020. arXiv:2006.00585.
7. K. Bhaila and X. Wu, “Cascading Failure Prediction in Power Grid Using Node and Edge Attributed Graph Neural Networks,” *IJCNN*, 2024. DOI: 10.1109/IJCNN60899.2024.10650986.
8. T. L. Baldwin, M. S. Tawfik and M. McQueen, “Contingency Analysis of Cascading Line Outage Events,” 2011.

## 19. Terminology

- **HILP:** high-impact, low-probability event.
- **RTO:** Recovery Time Objective; WP1 must define its operational calculation precisely.
- **SCOPF:** security-constrained optimal power flow.
- **STGNN/STHGNN:** spatio-temporal graph neural network / spatio-temporal heterogeneous graph neural network.
- **MARL:** multi-agent reinforcement learning.
- **CTDE:** centralized training with decentralized execution.
- **CVaR:** Conditional Value at Risk, used later to emphasize worst-tail outcomes.
- **World model/Predictor:** a learned representation of system dynamics developed in WP2, not in WP1.
- **Actor:** the recovery decision layer developed in WP3, not in WP1.
- **Safety layer:** feasibility filtering, including action masking, developed in WP3 but dependent on constraints formalized in WP1.

## 20. Primary provenance

The binding content in this file is derived from the submitted document **RESTORE - RESilient Topology Optimization for REcovery of Networks, Application for Baekeland Mandates, Call March 2026**, especially:

- lead-up and innovation goal: proposal pp. 2-3;
- scientific methodology and Predictor-Actor architecture: pp. 5-8;
- work-plan dependencies and WP1: pp. 8-10;
- Gantt chart and risk analysis: pp. 13-14;
- partner context: pp. 20-21.

The confirmed project start date of 1 August 2026 comes from post-submission project correspondence and is newer than the submitted proposal.
