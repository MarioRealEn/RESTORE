# RESTORE - WP6 Project Context and Working Specification

**Project:** RESTORE - RESilient Topology Optimization for REcovery of Networks  
**Programme:** VLAIO Baekeland Mandate  
**WP covered:** WP6 - Supply Chain Validation & Cross-Domain Quantitative Study  
**Domain:** Supply chains, with energy comparison  
**Project start:** 1 August 2026  
**Formal WP6 period:** M42-M48, approximately January-July 2030  
**Last updated:** 24 August 2026

## 1. Purpose and source hierarchy

This document is the main context source for WP6. It combines binding proposal content, current project facts and labelled working clarifications.

When supporting WP6:

- Treat cross-domain transfer as an empirical hypothesis whose limits are a primary result.
- Use the core-adapter framing; do not claim that energy and supply chains share identical physics.
- Distinguish architectural reuse, parameter reuse, adapter training and full retraining.
- Document negative transfer and domain-dominated cases rather than excluding them.
- Use domain-appropriate metrics and compare normalized quantities only where meaningful.
- Keep industrial data optional.
- Frame the output as validated decision-support research, not guaranteed autonomous control or a guaranteed SaaS product.

## 2. RESTORE context

RESTORE investigates fast, safe recovery of critical flow networks under cascading disruption and changing topology. Energy provides the primary methodological development environment: WP1 builds the benchmark, WP2 develops the physics-informed graph Predictor, WP3 develops risk-aware MARL control and WP4 validates the integrated system at scale. WP5 then separates reusable learning components from domain-specific adapters and builds the supply-chain testbed. WP6 performs the final empirical transfer study.

The project is a 48-month industrial PhD between DTAS and the M4S group at the University of Antwerp. Mario Real Enrique is the PhD researcher. Energy represents approximately 70% of the research effort and supply chains 30%; the second domain is selected to test transfer across different operational semantics.

## 3. Position of WP6

WP6 is the final cross-domain validation package. It consumes:

- **D2.1:** energy-trained STHGNN core;
- **D3.1:** risk-aware control framework;
- **D4.1-D4.2:** energy scaling, RTO and latency evidence;
- **D5.1:** modular core-adapter architecture;
- **D5.2:** constraint-substitution definitions;
- **D5.3:** supply-chain HILP datasets.

It produces:

- **D6.1:** supply-chain validation report;
- **D6.2:** cross-domain quantitative comparison;
- **D6.3:** final integrative peer-reviewed publication.

The project thesis is by publication, and the Gantt places the cross-domain paper and thesis milestones in the final project quarter.

## 4. Project questions and objectives relevant to WP6

WP6 directly addresses **Q4**: whether one framework can be validated in the energy and supply-chain domains.

It provides the empirical O1 test and extends O3-O7 to supply chains:

- **O1:** same architecture with changes limited to environment and constraint adapters;
- **O3:** predictive accuracy and feasibility in supply chains;
- **O4:** end-to-end decision latency and comparison with optimization;
- **O5:** recovery/service-restoration effectiveness;
- **O6:** tail-risk mitigation with CVaR;
- **O7:** scaling across the size-matched and full SupplyGraph-derived networks.

## 5. WP6 authoritative specification

### 5.1 Identity and timing

**Title:** WP6 - Supply Chain Validation & Cross-Domain Quantitative Study (Q4)  
**Formal duration:** M42-M48  
**Formal calendar mapping:** approximately January-July 2030  
**Domain:** Supply chain, with cross-domain energy comparison

The “Q4” in the title refers to project research question 4.

The Gantt schedules:

| Task | Gantt timing | Calendar mapping |
|---|---:|---|
| T6.1 World-model transfer and predictive validation | Q14-Q16 | Nov 2029-Jul 2030 |
| T6.2 MARL transfer and evaluation | Q15-Q16 | Feb-Jul 2030 |
| T6.3 Cross-domain comparison | Q16 | May-Jul 2030 |

Quarter bars are coarse and include preparatory work in the quarter containing M42.

### 5.2 Goal

Empirically evaluate transferability of the modelling and control framework to supply-chain networks, quantify the limits of cross-domain generalisation and identify structural conditions under which transfer succeeds or breaks down.

### 5.3 Research question

To what extent do world models and risk-aware control policies learned in energy networks generalise to supply chains, and which structural differences determine where transfer succeeds or fails?

### 5.4 Challenge

Determine whether models and policies developed under electrical-network physics remain valid in supply chains, where lead times, inventories, objectives, constraints and action semantics differ.

### 5.5 Intended contribution

Conduct controlled transfer experiments, quantify where and why generalisation succeeds or fails, identify structural invariants and establish the conditions under which the framework may support decision tools for different infrastructure operators.

## 6. WP6 tasks

### T6.1 - World-model transfer and predictive validation

**Objective mapping:** O1 empirical and O3 supply chain.

Reuse the WP2 STHGNN core unchanged and modify only the supply-chain adapter and constraints. Formal targets are:

- **MAPE <=10%**, or an equivalent metric justified by the data distribution;
- **<=1% feasibility violations**.

Compare predictive performance against:

- persistence or autoregressive baselines;
- sequence models such as LSTM or TCN;
- a simpler homogeneous ST-GNN.

The comparison must quantify what the graph-based world model adds under disruption. Report performance by target variable, horizon, scenario severity and topology, not only a global average.

### T6.2 - MARL transfer and evaluation

**Objective mapping:** O4, O5 and O6.

Deploy the WP3 controller without structural changes in the supply-chain environment. Evaluate:

- RTO or service-recovery time;
- service restoration;
- backorder duration;
- CVaR at alpha = 10%;
- end-to-end decision latency;
- capacity, inventory and service-constraint violations.

Supply-chain actions include flow rerouting and inventory balancing, with exact action semantics defined by the adapter.

Compare against:

- rolling-horizon MILP;
- base-stock policies;
- (s,S) inventory policies;
- other standard heuristics only if explicitly justified and documented.

### T6.3 - Cross-domain comparison

**Objective mapping:** O1; supports O4-O7.

Compare energy and supply chains across:

- predictive fidelity;
- feasibility and constraint compliance;
- latency and scaling;
- risk-sensitive recovery metrics;
- recovery failure modes.

Cross-domain generalisation is operationalized by quantifying deviations between domains, typically within a **5-10% envelope where meaningful**, while explicitly documenting cases in which domain differences dominate.

If relevant industrial data become available, extend the comparison to test whether benchmark patterns remain valid. Industrial data are not a dependency.

## 7. WP6 deliverables

### D6.1 - Supply-chain validation report

A reproducible report of predictive and control performance on the size-matched and full SupplyGraph-derived environments, including baselines, ablations, failures and constraint compliance.

### D6.2 - Cross-domain quantitative comparison

A common evidence structure separating directly comparable normalized quantities from domain-specific metrics, and explaining transfer successes, negative transfer and irreducible differences.

### D6.3 - Final integrative publication

A peer-reviewed paper on cross-domain resilience modelling. Its strongest framing is not universal transfer, but a controlled account of which structural and architectural conditions allow transfer and where the hypothesis fails.

## 8. Supply-chain experimental objects

| Element | WP6 interpretation |
|---|---|
| Nodes | Suppliers, factories, distribution centres, warehouses and customers according to the WP5 abstraction |
| Edges | Material/order/transport relationships with capacities, lead times and availability |
| State | Inventory, backlog, demand, in-transit flow, capacity, lead time, service status and topology |
| Disruptions | Demand or forecast shocks, supplier/facility outages, capacity degradation, lane closures and lead-time inflation |
| Actions | Flow rerouting, inventory balancing, allocation/order decisions and adapter-defined controls |
| Constraints | Flow conservation, inventory bounds, production/storage/transport capacity and service rules |
| Outcomes | Service restoration, delay/backlog reduction, persistent shortage, cascading delay or widespread service failure |

## 9. Transfer protocol distinctions

WP6 must separate at least four conditions where feasible:

1. **Frozen-core transfer:** energy core reused without updates; only supply-chain adapters are trained or configured.
2. **Fine-tuned transfer:** energy core initialized from WP2-WP3 and then updated on supply-chain data.
3. **Architecture-only transfer:** same architecture trained from scratch in supply chains.
4. **Domain-specific baselines:** non-graph forecasting and standard supply-chain optimization/control.

The formal WP5 wording says the core is kept frozen during transfer, while T6.2 says the controller is deployed without structural changes. Whether “without structural changes” also freezes every controller parameter is not fully specified in the proposal. The final protocol must resolve this explicitly and must not report architecture reuse as parameter transfer.

## 10. Cross-domain comparison principles

The comparison should distinguish:

- **structural similarity:** graph size, density, heterogeneity and locality;
- **dynamical similarity:** transition horizon, delays and propagation mechanisms;
- **constraint similarity:** conservation and capacity versus domain-specific feasibility;
- **control similarity:** action locality, authority and reversibility;
- **objective similarity:** restoration, service loss and tail risk;
- **observability:** completeness, noise and delay of current state.

Potential invariants may include capacity-constrained flow conservation, topology-dependent transitions and sequential interventions. These are hypotheses to evaluate, not assumptions to build into the conclusion.

## 11. Metrics and success criteria

### Predictor

- MAPE <=10%, or a documented equivalent appropriate to the target distribution;
- <=1% feasibility violations;
- comparison against persistence/AR, LSTM/TCN and homogeneous ST-GNN;
- error by scenario severity, target variable and horizon.

### Controller

- RTO/service recovery;
- service level and restored flow;
- backorder duration and total backlog;
- CVaR at alpha = 10%;
- end-to-end decision latency;
- violations and failure rate;
- comparison against rolling-horizon MILP and base-stock/(s,S) policies.

### Cross-domain

- deviations typically assessed within a 5-10% envelope only where the metrics are meaningfully aligned;
- explicit explanation when one domain falls outside that envelope;
- no forced success criterion for quantities with incompatible semantics.

## 12. Fair baseline and ablation design

- Use identical supply-chain scenarios for all compared methods.
- Match information availability and action timing.
- Give rolling-horizon MILP explicit compute budgets and feasibility rules.
- Separate core transfer effects from adapter capacity and training-data volume.
- Compare frozen, fine-tuned and from-scratch conditions without data leakage.
- Evaluate both the size-matched and full topology.
- Report compute cost, training cost and inference latency separately.
- Preserve negative-transfer cases.

## 13. Reproducibility requirements

Preserve:

- exact WP2/WP3/WP5 artifact versions;
- frozen-core and adapter parameter hashes;
- SupplyGraph versions and topology-construction records;
- train/validation/test and scenario-family splits;
- feature/unit mappings and normalization;
- time-step and lead-time semantics;
- model and controller training configurations;
- baseline solver and inventory-policy settings;
- seeds, compute hardware and timing protocol;
- per-scenario predictions, actions, constraints and outcomes;
- cross-domain normalization and metric-alignment rules.

## 14. Risks relevant to WP6

### Negative transfer

Energy-trained representations or policies may encode assumptions that do not hold with lead times, inventory and delayed effects. Treat this as a scientific result and compare against architecture-only and from-scratch baselines.

### Metric non-equivalence

Voltage fidelity, load restoration, inventory error and service recovery have different semantics. Use normalized comparisons only with explicit justification.

### R5 - Lack of industrial data

SupplyGraph and synthetic HILP scenarios are sufficient for the formal study. Industrial cases are complementary.

### Model and policy bias

Transferred components may exploit adapter approximations. Ground final evaluation in the supply-chain simulator and report domain-specific failure cases.

## 15. Open WP6 design decisions

1. Whether controller parameters are frozen, fine-tuned or retrained under T6.2.
2. Exact supply-chain target variables and prediction horizon.
3. MAPE treatment near zero and any replacement metric.
4. Feasibility-violation definition and aggregation.
5. Supply-chain RTO and service-restoration definitions.
6. CVaR loss definition and rare-event sampling protocol.
7. Rolling-horizon MILP horizon, solver budget and objective.
8. Base-stock and (s,S) calibration procedure.
9. Cross-domain normalization and 5-10% envelope calculation.
10. Statistical tests and sample sizes.
11. Full-topology scalability protocol.
12. Use and governance of any industrial extension data.

## 16. Practical WP6 completion gate

- Frozen-core, fine-tuned and from-scratch conditions are clearly distinguished.
- T6.1 reports predictive accuracy and feasibility against all committed baseline families.
- T6.2 reports recovery, service, tail risk, latency and violations against rolling MILP and inventory-policy baselines.
- Size-matched and full SupplyGraph-derived topologies are both evaluated.
- Cross-domain comparisons use defensible metric mappings.
- Negative-transfer and domain-dominated cases are preserved and explained.
- All target claims include uncertainty and failure-rate reporting.
- D6.1-D6.2 can be reproduced from scenario-level records.
- D6.3 and the thesis synthesis state the limits of transfer explicitly.

## 17. Publication and valorisation framing

The final paper should emphasize conditions and limits:

- what transferred without structural change;
- which adapters were necessary;
- whether parameters, representations or only architecture transferred;
- where supply-chain dynamics caused negative transfer;
- which recovery principles remained invariant.

RESTORE should be presented as validated, constraint-aware decision support. The first industrial path is offline resilience stress testing and human-in-the-loop analysis. Reusable components and selective productization follow only if evidence supports them; the project does not guarantee autonomous control or a SaaS product.

## 18. Literature-review lanes

1. Transfer learning and negative transfer on graphs.
2. Cross-domain world-model evaluation.
3. Multi-agent inventory and logistics control.
4. Rolling-horizon MILP and standard inventory policies.
5. Supply-chain resilience, service recovery and backlog metrics.
6. Distributional RL and tail risk in supply chains.
7. Cross-domain metric alignment and benchmark methodology.
8. Structural invariants in capacity-constrained flow networks.

## 19. WP6-relevant proposal references

1. A. T. Wasi, M. D. S. Islam and A. R. Akib, “SupplyGraph: A Benchmark Dataset for Supply Chain Planning using Graph Neural Networks,” 2024. arXiv:2401.15299.
2. A. T. Wasi, M. D. S. Islam and A. R. Akib, “SupplyGraph (dataset and code repository),” GitHub.
3. J. Liu, J. Wang and H. Lin, “Coordinated Physics-Informed Multi-Agent Reinforcement Learning for Risk-Aware Supply Chain Optimization,” *IEEE Access*, 2025.
4. G. Ziegner et al., “Iterative Multi-Agent Reinforcement Learning: A novel approach toward real-world multi-echelon inventory optimization,” 2025. arXiv:2503.18201.
5. R. Herding and L. Monch, “A rolling horizon planning approach for short-term demand supply matching,” *Central European Journal of Operations Research*, 2024.
6. E. E. Kosasih and A. Brintrup, “A machine learning approach for predicting hidden links in supply chains with graph neural networks,” *International Journal of Production Research*, 2022.

## 20. Primary provenance

Binding content is derived from the submitted RESTORE Baekeland proposal, especially O1-O7 on p. 3, the cross-domain rationale on pp. 5-8, WP6 on pp. 12-13, and the Gantt/risk analysis on pp. 13-14. The explicit separation of transfer conditions, cautious transfer claim and staged decision-support/productization framing are post-submission working clarifications.
