# RESTORE - WP3 Project Context and Working Specification

**Project:** RESTORE - RESilient Topology Optimization for REcovery of Networks  
**Programme:** VLAIO Baekeland Mandate  
**WP covered:** WP3 - Control and Coordination  
**Domain:** Energy systems  
**Project start:** 1 August 2026  
**Formal WP3 period:** M24-M36, approximately July 2028-July 2029  
**Last updated:** 24 August 2026

## 1. Purpose and source hierarchy

This is the main context source for a ChatGPT Project supporting WP3. It combines binding proposal commitments, current post-submission project facts and explicitly labelled working clarifications.

When supporting WP3:

- Frame the committed method as **risk-aware MARL with CTDE, CVaR optimization and a safety/action-masking layer**.
- Do not say that the project is locked to MAPPO. The exact MARL algorithm remains an open choice.
- Treat attention or MAAC as a possible critic-scalability mechanism, not the committed architecture.
- Keep the distinction among centralized, CTDE and fully decentralized baselines explicit.
- Do not claim that training makes actions safe. The safety layer and independent validation remain necessary.
- Limit topology-generalisation claims to outages and switching within the same network family, including held-out contingencies.
- Present RESTORE as simulated, constraint-aware recovery decision support, not as a replacement for operators, protection systems, frequency-control reserves or balancing markets.

## 2. RESTORE context

Critical flow networks are optimized for stable operation, yet recovery becomes difficult when disruptions propagate, topology changes and decisions must be made under incomplete information and hard constraints. RESTORE studies a topology-aware Predictor-Actor framework: a physics-informed graph world model represents the disrupted state, an Actor selects recovery actions, and a safety layer rejects infeasible actions. Energy is the primary development domain; supply chains later test whether the same structural principles transfer.

RESTORE is a 48-month industrial PhD between DTAS and the M4S group at the University of Antwerp. Mario Real Enrique is the PhD researcher, with academic direction from Prof. Peter Hellinckx and Dr. Renzo Massobrio. Approximately 70% of the effort is in energy and 30% in supply chains.

## 3. Position of WP3

WP3 develops the **Actor/control component** after WP1 and WP2 establish the experimental and predictive foundations.

Primary inputs are:

- **D1.1:** high-fidelity energy simulation environment;
- **D1.2:** MILP/SCOPF, rule-based and heuristic recovery baselines;
- **D1.3:** HILP disruption scenarios;
- **D2.1:** pretrained physics-informed world model;
- **D2.2:** predictive-fidelity and feasibility evidence.

WP3 outputs:

- **D3.1:** the risk-aware decentralized MARL control framework, reused in WP4-WP6;
- **D3.2:** quantitative RTO and CVaR evaluation;
- **D3.3:** the second committed peer-reviewed paper.

The project sequence is a validation gate: WP3 should not silently rely on a world model whose limitations under disruption have not been quantified.

## 4. Project questions and objectives relevant to WP3

WP3 primarily addresses **Q5**: how safety and stability can be maintained when decisions are grounded in physics-consistent state estimation and optimized for tail-risk mitigation.

Relevant objectives are:

- **O4:** compare learning-based and optimization-based decisions on quality and latency;
- **O6:** evaluate distributional RL with CVaR at alpha = 10%, targeting a 15-20% reduction in CVaR loss against risk-neutral control;
- **O7:** study scalable decentralized coordination and later inference scaling.

WP3 also supplies the topology-aware control needed for O5, whose full RTO challenge is evaluated in WP4.

## 5. WP3 authoritative specification

### 5.1 Identity and timing

**Title:** WP3 - Control and Coordination (Q5)  
**Formal duration:** M24-M36  
**Formal calendar mapping:** approximately July 2028-July 2029  
**Domain:** Energy

The quarter-level Gantt schedules:

| Task | Gantt timing | Calendar mapping |
|---|---:|---|
| T3.1 Decentralized agent design | Q8-Q10 | May 2028-Jan 2029 |
| T3.2 Distributional RL and CVaR | Q10-Q12 | Nov 2028-Jul 2029 |
| T3.3 Cooperative reward engineering | Q10-Q12 | Nov 2028-Jul 2029 |
| T3.4 Safety layer | Q10-Q12 | Nov 2028-Jul 2029 |

The formal month range remains authoritative; quarter bars show coarse overlap around the boundary months.

### 5.2 Goal

Investigate how risk-aware MARL can coordinate recovery actions in disrupted power systems while respecting operational and physical constraints. Study decentralized decision mechanisms that allow multiple components or regions to act locally while supporting system-level recovery under uncertainty and evolving network complexity.

### 5.3 Research question

Can risk-aware decentralized MARL using CTDE and CVaR optimization coordinate recovery actions in disrupted power networks, reduce tail risk and recovery time, and maintain operational safety constraints? By how much?

### 5.4 Challenge

Coordinate distributed recovery actions while managing cascading disruption, non-stationarity, tail risk and strict safety constraints. The method must balance local decision autonomy with system-wide stability and avoid both centralized bottlenecks and uncoordinated local behaviour.

### 5.5 Intended contribution

Design and evaluate a risk-aware MARL framework combining CTDE, CVaR-based optimization, cooperative objectives and feasibility-enforcing safety layers. The contribution is the integrated, topology-aware and constraint-compliant recovery framework and its controlled evaluation, not a claim that MARL itself is new.

## 6. WP3 tasks

### T3.1 - Decentralized agent design with CTDE

**Objective mapping:** O4 and O7.

Investigate CTDE strategies and compare them against:

- fully centralized control;
- fully decentralized or independent-agent control;
- the non-learning recovery baselines inherited from WP1 where meaningful.

Analyse recovery performance, decision latency and failure modes such as:

- miscoordination;
- oscillatory actions;
- local improvements that harm the wider system;
- overly conservative policies;
- degradation as the number of agents grows.

Agent boundaries, local observations and controllable actions must be explicit. “Decentralized” must refer to execution-time information and action ownership, not merely to a multi-agent label.

### T3.2 - Distributional RL and CVaR optimization

**Objective mapping:** O6.

Model the return distribution rather than only expected return and optimize **CVaR with alpha = 10%** to emphasize worst-tail outcomes. Compare risk-sensitive policies against risk-neutral equivalents on the same HILP scenarios.

Experiments must report whether tail-risk reduction is achieved, the nominal-performance cost of risk aversion and the stability of CVaR estimates under finite rare-event samples.

### T3.3 - Cooperative reward engineering

**Objective mapping:** O6.

Design and evaluate reward structures that align local decisions with system resilience, including recovery speed, service restoration, stability and constraint compliance. Prevent locally optimal actions that worsen global cascading risk.

Reward components and weights must be ablated. Constraint enforcement should not be hidden inside large penalties when the proposal assigns hard infeasibility to the safety layer.

### T3.4 - Safety layer

**Objective mapping:** O4 and O6.

Implement action masking that dynamically removes actions predicted or known to violate operational limits, including overload and voltage constraints. Evaluate:

- constraint compliance with and without masking;
- whether masking changes recovery performance;
- whether it accelerates learning by excluding meaningless exploration;
- cases where conservative masks remove useful actions;
- residual risks that cannot be guaranteed by one-step masking.

The safety layer filters feasible actions; it does not prove global trajectory safety unless such a guarantee is separately established.

## 7. WP3 deliverables

### D3.1 - Risk-aware decentralized MARL framework

A reproducible CTDE-based control framework with documented agent definitions, observations, actions, critic/training information, distributional-return method, CVaR objective, reward and safety interfaces.

### D3.2 - Quantitative RTO and tail-risk evaluation

A controlled comparison of coordination architectures, risk-neutral versus CVaR policies, reward variants and safety-layer variants using RTO, CVaR, recovery effectiveness, violations and latency.

### D3.3 - Second peer-reviewed paper

A paper focused on risk-aware control. The intended novelty is the integration and evaluation of topology-aware coordination, tail-risk optimization and constraint enforcement for cascading recovery.

## 8. Control-system objects WP3 must define

| Element | WP3 interpretation |
|---|---|
| Agents | Regional controllers or controllable component groups; exact granularity is open |
| Local observation | Current local graph state plus the information allowed under decentralized execution |
| Global training information | System-level state or aggregated graph representation available to the critic during CTDE |
| Actions | Feasible recovery interventions such as switching, redispatch and load shedding, inherited from WP1 |
| Shared objective | System recovery, service restoration, stability and tail-risk mitigation |
| Safety mask | State-dependent action feasibility under voltage, thermal and operational limits |
| Outcome distribution | Episode returns or recovery losses used for distributional RL and CVaR |
| Primary evaluation | RTO, CVaR loss, unserved energy, violations, decision latency and failure modes |

## 9. Working clarification: Predictor and Actor roles

**Status: post-proposal working clarification.**

The WP2 world model is pretrained and fixed while the Actor is trained. It may support imagined consequences or controlled rollouts during training, with periodic checks against OpenDSS/pandapower to limit model bias.

During inference:

- the Actor applies its learned policy to the current observed or estimated state;
- if the state is complete and reliable, the world model need not predict the next state;
- if observations are incomplete, noisy or delayed, the Predictor may estimate the current state;
- the proposed action still passes through the safety layer;
- real observations provide the next state.

Training on safe trajectories does not guarantee that deployment actions are safe. Masking and independent validation remain required.

## 10. Working clarification: topology and critic scalability

The intended topology scope is edge-level changes within the same network family, such as outages and switching. Training should include varied edge status and domain-randomized contingencies; evaluation should include held-out contingencies.

A critic based on fixed concatenation of every agent observation risks dimensional explosion and brittle topology dependence. A possible mitigation is a topology-aware graph or attention critic that consumes current connectivity, edge availability, capacities, masks and candidate actions. Global mean pooling or mechanisms such as MAAC are options, not preselected commitments.

## 11. Evaluation and success criteria

WP3 should evaluate:

- CTDE versus centralized and fully decentralized control;
- CVaR policy versus an otherwise comparable risk-neutral policy;
- reward ablations;
- safety layer on versus off;
- known versus held-out disruption/topology families;
- multiple seeds with uncertainty intervals and failure-rate reporting.

Core metrics are:

- RTO and service restoration;
- CVaR loss at alpha = 10%;
- unserved energy;
- voltage/thermal and other constraint violations;
- average and tail decision latency;
- oscillation, miscoordination and intervention count.

The project-level O6 target is a **15-20% CVaR-loss reduction** relative to risk-neutral control. The >=25% RTO challenge and large-scale latency targets belong to WP4, though WP3 must provide the measurements needed to test them.

## 12. Reproducibility requirements

Preserve:

- exact environment, HILP dataset and world-model versions;
- agent partitioning and observation/action spaces;
- training algorithm and hyperparameters;
- critic inputs and aggregation mechanism;
- return-distribution representation and CVaR estimator;
- reward equations, weights and normalization;
- safety-mask rules and feasibility tolerances;
- training seeds, episode budgets and stopping rules;
- simulator-grounding schedule;
- baseline configurations and compute hardware;
- scenario-level trajectories and policy checkpoints.

Evaluation scenarios and seeds must be identical across the principal ablations.

## 13. Proposal risks relevant to WP3

### R2 - World-model bias

Agents may exploit predictor errors. Periodically validate actions and rollouts against OpenDSS/pandapower and retrain the world model on discovered failures.

### R3 - Non-stationarity and scaling instability

Simultaneous policy updates may destabilize training, and world-model errors may accumulate. Candidate mitigations include iterative or phased MARL, entropy regularization, controlled rollout horizons and periodic simulator grounding.

### R4 - Centralized-critic dimensionality

Avoid an unstructured concatenated critic at scale. Use fixed-size graph aggregation or attention to focus on relevant topological neighbours when supported by evidence.

### R5 - Lack of industrial data

Open IEEE benchmarks and domain randomization remain the primary basis. Industrial instances are complementary rather than required.

## 14. Open WP3 design decisions

1. Agent granularity and ownership of controllable assets.
2. Local observation radius and communication assumptions.
3. Exact CTDE algorithm; the project is not locked to MAPPO.
4. Centralized and decentralized comparator definitions.
5. Graph/attention critic architecture and pooling mechanism.
6. Distributional-return parameterization and CVaR estimator.
7. Reward components, weights and credit assignment.
8. Training use of the fixed world model versus high-fidelity simulator.
9. Grounding frequency and response to model-bias failures.
10. Safety-mask horizon, conservativeness and fallback when no action is feasible.
11. Treatment of continuous, discrete and hybrid recovery actions.
12. Statistical protocol for rare-event and tail-risk comparison.
13. Operational gate for handing D3.1 to WP4.

## 15. Practical WP3 completion gate

- All agent, observation, action and information assumptions are documented.
- CTDE, centralized and fully decentralized comparators use a fair common environment.
- Risk-neutral and CVaR policies differ only in controlled factors.
- Reward and safety-layer ablations are complete.
- Constraint compliance and failure modes are reported, not hidden by average return.
- Held-out edge-level contingencies are evaluated.
- Simulator checks show whether the policy exploits world-model error.
- D3.1 is reusable by WP4 and preserves the interfaces needed by WP5.
- D3.3 is submitted or ready for submission with reproducible evidence.

## 16. Literature-review lanes

1. CTDE for power-system control and recovery.
2. Centralized versus decentralized control under changing topology.
3. Distributional RL and coherent risk measures.
4. CVaR policy gradients and finite-sample tail estimation.
5. Cooperative reward design and multi-agent credit assignment.
6. Safe RL, action masking and constrained MDPs.
7. Graph and attention critics for scalable MARL.
8. Model-bias mitigation in model-based MARL.
9. Power-system remedial control and restoration benchmarks.

## 17. WP3-relevant proposal references

1. R. Hossain et al., “Topology-aware reinforcement learning for voltage control: Centralized and decentralized strategies,” *IEEE Transactions on Industry Applications*, 61(4), 2025.
2. A. Tamar et al., “Policy Gradient for Coherent Risk Measures,” 2015. arXiv:1502.03919.
3. M. G. Bellemare, W. Dabney and R. Munos, “A Distributional Perspective on Reinforcement Learning,” 2017. arXiv:1707.06887.
4. M. Jin, “Reinforcement Learning Meets the Power Grid: A Contemporary Survey with Emphasis on Safety and Multi-agent Challenges,” *Foundations and Trends in Electric Energy Systems*, 2025.
5. Y. Wu et al., “Multiagent Reinforcement Learning in Enhancing Resilience of Microgrids under Extreme Weather Events,” *Expert Systems with Applications*, 2026.
6. T. Lan et al., “Maskable PPO-Based Topology Control for Reverse Power Flow Mitigation in PV-Rich Distribution Networks,” *Electronics*, 2025.
7. J. Liu, J. Wang and H. Lin, “Coordinated Physics-Informed Multi-Agent Reinforcement Learning for Risk-Aware Supply Chain Optimization,” *IEEE Access*, 2025.

## 18. Primary provenance

Binding content is derived from the submitted RESTORE Baekeland proposal, especially the project architecture on pp. 5-8, WP3 on pp. 10-11, and the Gantt/risk analysis on pp. 13-14. The MAPPO constraint, limited topology scope, critic guidance and training/inference clarification are post-submission working decisions.
