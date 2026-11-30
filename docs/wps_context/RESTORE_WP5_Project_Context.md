# RESTORE - WP5 Project Context and Working Specification

**Project:** RESTORE - RESilient Topology Optimization for REcovery of Networks  
**Programme:** VLAIO Baekeland Mandate  
**WP covered:** WP5 - Cross-Domain Architectural Abstraction  
**Domains:** Energy and supply chains  
**Project start:** 1 August 2026  
**Formal WP5 period:** M30-M45, approximately January 2029-April 2030  
**Last updated:** 24 August 2026

## 1. Purpose and source hierarchy

This document is the main context source for WP5. It combines binding proposal commitments, current project facts and labelled working clarifications.

When supporting WP5:

- Use the **core-adapter** framing: reusable graph/prediction/recovery-control core; domain-specific physics, constraints, environments, action spaces and metrics.
- Treat transferability as a hypothesis to test, not a universal property.
- Keep the learning core fixed during the formal transfer experiment unless the protocol explicitly distinguishes another ablation.
- Do not disguise domain-specific semantics inside the supposedly generic core.
- Separate architectural reuse from parameter transfer, retraining and performance transfer.
- Preserve fair cross-domain comparisons without forcing physically meaningless metric equivalence.
- Remember that supply chains come second to test transfer using a contrasting domain, not because logistics is less important.

## 2. RESTORE context

RESTORE studies recovery in capacity-constrained flow networks whose topology and state evolve during disruption. The energy phase develops a physics-informed graph Predictor, a risk-aware decentralized Actor and a safety layer. The supply-chain phase tests whether this framework can be decomposed into a reusable core plus domain-specific adapters without claiming that Kirchhoff-governed grids and lead-time-driven supply chains are physically identical.

The project is a 48-month Baekeland industrial PhD between DTAS and the M4S group at the University of Antwerp. Mario Real Enrique is the PhD researcher. Approximately 70% of the effort is in energy and 30% in supply chains.

## 3. Position of WP5

WP5 overlaps with late energy validation and prepares the cross-domain experiment. It consumes:

- **D2.1:** the Predictor/world-model core;
- **D3.1:** the risk-aware recovery controller and safety interface;
- the benchmark design principles from D1.1-D1.3;
- the energy scaling evidence from WP4 as it becomes available.

WP5 is not the final cross-domain performance test. It defines the architecture, constraint translation and supply-chain test environment needed by WP6.

Its outputs are:

- **D5.1:** modular architecture specifics;
- **D5.2:** constraint-substitution documentation;
- **D5.3:** curated supply-chain HILP stress-test datasets.

## 4. Project questions and objectives relevant to WP5

WP5 primarily addresses **Q4**, the cross-domain validation question, and prepares evidence for Q1-Q3.

Relevant objectives are:

- **O1:** demonstrate whether the same architecture can operate in energy and logistics with adaptation limited to environment definitions and physics/constraint layers;
- **O2:** build comparable benchmark environments on IEEE RTS-24 and a >=24-node SupplyGraph-derived multi-echelon network;
- **O7:** preserve an architecture whose computational limits can be compared across network sizes and topologies.

## 5. WP5 authoritative specification

### 5.1 Identity and timing

**Title:** WP5 - Cross-Domain Architectural Abstraction (Q4)  
**Formal duration:** M30-M45  
**Formal calendar mapping:** approximately January 2029-April 2030  
**Domains:** Energy and supply chain

The “Q4” in the title is project research question 4, not calendar quarter 4.

The Gantt schedules:

| Task | Gantt timing | Calendar mapping |
|---|---:|---|
| T5.1 Core-adapter separation | Q10-Q12 | Nov 2028-Jul 2029 |
| T5.2 Constraint substitution | Q11-Q12 | Feb-Jul 2029 |
| T5.3 Supply-chain environment | Q12-Q14 | May 2029-Jan 2030 |
| T5.4 Supply-chain HILP scenarios | Q13-Q15 | Aug 2029-Apr 2030 |

The quarter bars are coarse and overlap the formal boundary months.

### 5.2 Goal

Evaluate whether the learning mechanisms developed in WP2-WP3 can transfer from energy to supply chains by adapting only domain-specific interfaces, constraints and environments, and assess whether the modelling and control principles transfer with minimal structural modification.

### 5.3 Research question

Can the STHGNN-MARL framework maintain recovery performance and near-real-time capability as the application domain changes? Can infrastructure recovery be decomposed into a domain-agnostic learning core and domain-specific constraint adapters?

### 5.4 Challenge

Maintain predictive and control effectiveness as network size, density, time semantics and operational interactions change, without either over-generalizing the core or rebuilding a different architecture for the second domain.

### 5.5 Intended contribution

Develop a proof-of-concept modular core-adapter architecture, define explicit constraint substitutions and construct controlled supply-chain benchmarks for later transfer experiments. Establish the computational limits and potential transferability of the architecture rather than claiming universal domain invariance.

## 6. WP5 tasks

### T5.1 - Core-adapter separation

**Objective mapping:** O1.

Modularize the Predictor-Actor framework into:

- a core graph engine;
- a domain physics/constraint adapter;
- a safety and action-masking interface;
- an action abstraction layer;
- environment-specific observation and transition interfaces.

The core is kept frozen during the formal transfer experiment; only adapters and environment interfaces change. The exact boundary must be documented at code, parameter and data-schema levels.

### T5.2 - Constraint-substitution framework

**Objective mapping:** O1.

Express domain substitutions through a common interface. Proposal examples are:

| Energy concept | Supply-chain analogue |
|---|---|
| Kirchhoff or nodal power balance | Flow or mass conservation |
| Thermal line limits | Transport, production or storage capacity |
| Voltage and state-of-charge bounds | Inventory or service-state bounds |
| Switching and redispatch feasibility | Lane availability, allocation and rerouting feasibility |

This is an interface mapping, not a claim that the physical equations are interchangeable. The adapter must retain the distinct time dynamics, feasibility conditions and semantics of each domain.

### T5.3 - Supply-chain environment design

**Objective mapping:** O2.

Construct a size-matched **>=24-node multi-echelon topology** from the SupplyGraph dataset for fair cross-domain comparison. Candidate construction methods are:

- principled subgraph selection;
- coarsening or aggregation of facilities;
- a hybrid approach.

Validate the selected construction so it preserves important demand, lead-time and capacity statistics. Retain the full SupplyGraph-derived topology for separate scale tests rather than treating the reduced graph as the entire domain.

### T5.4 - Supply-chain HILP scenario generation

**Objective mapping:** O2.

Generate synthetic HILP stress scenarios using:

- demand surges and forecast shocks;
- supplier or facility outages;
- production or transport capacity degradation;
- lane closures;
- lead-time inflation.

The scenarios should generate cascading delay and backlog trajectories under capacity and service constraints. Produce scenarios on both:

1. the size-matched >=24-node topology;
2. the full SupplyGraph-derived topology.

This supports controlled cross-domain ablations and later scalability validation.

## 7. WP5 deliverables

### D5.1 - Modular architecture specifics

Documentation and implementation of the core, adapters, interfaces, permitted substitutions and frozen components.

### D5.2 - Constraint-substitution documentation

A precise mapping of conservation rules, capacity constraints, bounds, actions, feasibility checks and metrics, including concepts that do not admit a valid one-to-one mapping.

### D5.3 - Curated supply-chain HILP datasets

Versioned stress-test datasets for the size-matched and full SupplyGraph-derived topologies, including scenario metadata, trajectories, severity labels and reproducible generation settings.

WP5 has no separately committed peer-reviewed-paper deliverable. Its principal publication output is integrated into D6.3 in WP6.

## 8. Cross-domain objects

### Energy

- **Nodes:** buses/substations and heterogeneous generators, loads and storage where represented.
- **Edges:** lines, transformers and switchable electrical connections.
- **Actions:** switching, redispatch, remedial control and load shedding.
- **Potential result:** stable recovery, partial service restoration, persistent violations, further cascade or collapse.

### Supply chain

- **Nodes:** suppliers, factories, distribution centres, warehouses and customers, depending on the selected SupplyGraph abstraction.
- **Edges:** material, order and transport relationships with capacity and lead-time attributes.
- **Actions:** flow rerouting, inventory balancing, order or allocation decisions and other adapter-defined feasible controls.
- **Potential result:** service restoration, reduced backlog and delay, persistent shortage, cascading delay or network-wide service failure.

## 9. Core versus adapter contract

The formal boundary should specify at least:

| Layer | Intended status during transfer |
|---|---|
| Graph-learning/message-passing core | Reused and frozen in the formal transfer condition |
| Domain feature encoder | Must be classified explicitly as core or adapter |
| Physics/conservation equations | Domain adapter |
| Constraint residuals and projection | Domain adapter through a common interface |
| Action semantics | Domain action adapter |
| Safety mask implementation | Shared interface with domain-specific feasibility logic |
| Environment transition model | Domain specific |
| Units and time step | Domain specific |
| Performance metrics | Domain specific, with a documented comparison layer |

If an experiment fine-tunes the core, it must be labelled as a separate adaptation baseline rather than evidence that the frozen-core hypothesis succeeded.

## 10. Benchmark comparability

The size-matched comparison is intended to control gross graph size, not to make the domains identical. Comparability should be assessed across:

- node and edge count;
- graph density and degree distribution;
- relation and node-type diversity;
- disruption severity strata;
- action-space size;
- episode horizon and time semantics;
- capacity tightness and service stress;
- compute budget.

Domain-specific statistics must remain meaningful. For example, voltage error and backorder error do not need to share the same raw unit; the comparison layer should use normalized or task-aligned measures only where defensible.

## 11. Reproducibility requirements

Preserve:

- exact WP2-WP3 core versions and frozen parameter hashes;
- adapter APIs and domain-specific implementations;
- SupplyGraph source version and license/provenance;
- graph-selection, coarsening or aggregation procedure;
- statistics used to validate the reduced topology;
- scenario distributions, seeds and severity definitions;
- full and size-matched topology identifiers;
- time-step, lead-time and demand-generation rules;
- every domain mapping and documented non-mapping;
- compute environment and interface tests.

## 12. Risks relevant to WP5

### R1 - Information asymmetry and heterogeneity

Node and relation types differ substantially across domains. Preserve type-specific adapters and use controlled representation ablations rather than collapsing every entity into one homogeneous schema.

### R5 - Lack of industrial data

SupplyGraph and synthetic stress scenarios are the formal foundation. Industrial logistics data may complement the benchmark if available but are not required.

### Cross-domain semantic mismatch

This is the core scientific risk even though it is not listed separately in the proposal risk table. A common interface may conceal irreducible differences in time delays, control authority, observability or conservation. The correct output may be a documented transfer boundary or failure condition.

## 13. Open WP5 design decisions

1. Exact definition of the frozen core.
2. Whether feature encoders and temporal modules belong to core or adapters.
3. Common tensor/schema contract for nodes, edges, time and actions.
4. Constraint representation and substitution API.
5. Action abstraction shared across domains.
6. SupplyGraph node and edge types used in the operational environment.
7. Size-matched construction method: subgraph, coarsening or hybrid.
8. Statistics and tolerances used to validate representativeness.
9. Supply-chain transition dynamics, time step and lead-time model.
10. HILP severity and cascading-delay definitions.
11. Fairness controls for action-space size and episode horizon.
12. Which transfer baselines are compared: frozen, fine-tuned and trained-from-scratch.

## 14. Practical WP5 completion gate

- Core and adapters are separated in implementation and documentation.
- The frozen-core transfer condition is technically enforceable and auditable.
- Energy-to-supply-chain constraint substitutions and non-substitutions are explicit.
- The size-matched network has >=24 nodes and preserves predefined demand, lead-time and capacity statistics.
- The full SupplyGraph-derived topology is retained for separate scalability tests.
- HILP scenarios cover both demand-side and supply/transport disruptions.
- D5.3 scenarios are reproducible and stratified by severity and difficulty.
- The environment exposes all inputs, actions, constraints and metrics needed by WP6.

## 15. Publication and interpretation

The core claim is not “one model works everywhere.” It is that RESTORE tests whether infrastructure recovery can be decomposed into a reusable core and domain-specific adapters, and identifies where that decomposition succeeds or fails.

Strong scientific outcomes include:

- a successful frozen-core transfer under clearly defined conditions;
- evidence that only part of the core transfers;
- a formal or empirical explanation of negative transfer;
- identification of structural invariants and domain-specific exceptions.

Valorisation should be staged: offline stress testing and human-in-the-loop decision support first, reusable components later, and selective productization only after validation.

## 16. Literature-review lanes

1. Domain adaptation and transfer learning on graphs.
2. Modular neural architectures and frozen-core evaluation.
3. Physics adapters and constraint interfaces.
4. Supply-chain graph datasets and multi-echelon simulation.
5. Graph coarsening, subgraph sampling and statistic preservation.
6. Supply-chain disruption propagation and cascading backlog.
7. Cross-domain benchmark design and negative-transfer analysis.
8. Common representations for capacity-constrained flow networks.

## 17. WP5-relevant proposal references

1. A. T. Wasi et al., “Graph neural networks in supply chain analytics and optimization: Concepts, perspectives, datasets, and benchmarks,” 2024.
2. A. T. Wasi, M. D. S. Islam and A. R. Akib, “SupplyGraph: A Benchmark Dataset for Supply Chain Planning using Graph Neural Networks,” 2024. arXiv:2401.15299.
3. A. T. Wasi, M. D. S. Islam and A. R. Akib, “SupplyGraph (dataset and code repository),” GitHub.
4. J. Liu, J. Wang and H. Lin, “Coordinated Physics-Informed Multi-Agent Reinforcement Learning for Risk-Aware Supply Chain Optimization,” *IEEE Access*, 2025.
5. E. E. Kosasih and A. Brintrup, “A machine learning approach for predicting hidden links in supply chains with graph neural networks,” *International Journal of Production Research*, 2022.
6. “Topological solvability and DAE-index conditions for mass flow controlled pumps in liquid flow networks,” 2016.

## 18. Primary provenance

Binding content is derived from the submitted RESTORE Baekeland proposal, especially O1-O2 on p. 3, the cross-domain rationale on pp. 5-8, WP5 on pp. 11-12, and the Gantt/risk analysis on pp. 13-14. The insistence that transfer is tested rather than universal, and the staged decision-support/productization framing, are post-submission working decisions.
