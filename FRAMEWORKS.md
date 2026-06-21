# Frameworks and sources

The contract, the four-band structure, the governance spine, and the opinions in
[`PRINCIPLES.md`](./PRINCIPLES.md) are a synthesis. The synthesis is the contribution. It stands on public,
widely used frameworks, and this page names each one so the line between what is borrowed and what is
integrated here is clear. Nothing below is proprietary to any organisation or course; every item is a public
standard, a published paper, or an established method, used here at the contract altitude rather than
reproduced.

Where this reference uses a framework, it uses the public version and cites it. It does not reproduce any
organisation's internal or proprietary adaptation of these ideas.

## The governance and trustworthy-AI spine

| Framework | Canonical source | Used here for |
|---|---|---|
| OECD AI Principles | OECD (2019, updated 2024) | the values layer: shared vocabulary for trustworthy AI |
| NIST AI Risk Management Framework (AI RMF 1.0) | NIST (2023): Govern, Map, Measure, Manage | the neutral risk-management process at the core of the spine |
| ISO/IEC 42001:2023 | ISO/IEC | the management-system layer: operating governance at scale (plan-do-check-act) |
| ISO/IEC 23894:2023 | ISO/IEC | AI-specific risk-management guidance |
| EU AI Act (Reg. (EU) 2024/1689) | European Union | a worked example in the swappable jurisdiction slot: risk tiers, provider vs deployer roles |
| GDPR (Reg. (EU) 2016/679) | European Union | the privacy example in the jurisdiction slot |
| EU HLEG Ethics Guidelines for Trustworthy AI | EU High-Level Expert Group (2019) | the trust dimensions a system must build in by design |
| ISO/IEC 27001 | ISO/IEC | the repeatable-and-auditable management-system analogy |

## Discover & Scope

| Framework | Canonical source | Used here for |
|---|---|---|
| Hype Cycle | Gartner | placing an opportunity on a maturity-timing curve |
| PESTEL analysis | established strategy method | external-feasibility scan |
| SWOT | established strategy method | internal-feasibility scan |
| Value Chain | Michael Porter (1985) | where value and data concentrate in a process |
| SIPOC | process-improvement method (Six Sigma lineage) | mapping suppliers-inputs-process-outputs-customers and AI insertion points |
| Business Process Reengineering | Michael Hammer, "Reengineering Work: Don't Automate, Obliterate" (HBR, 1990) | "don't pave the cow paths": redesign before automating |
| Data Readiness Levels | Neil Lawrence (2017) | the data-readiness ladder |

## Decide & Specify

| Framework | Canonical source | Used here for |
|---|---|---|
| Value vs Effort matrix | established prioritization method | first-pass triage |
| ICE scoring | established prioritization method | impact-times-confidence-over-effort reconciliation |
| MoSCoW | DSDM | must/should/could/won't scoping |
| RICE, WSJF | established prioritization methods (heavier variants) | named as the next step up from ICE |
| Model Cards | Mitchell et al. (2019) | a first-class artifact promoted into the requirements spec |

## Build (delivery, quality, risk)

| Framework | Canonical source | Used here for |
|---|---|---|
| Agile Manifesto | Beck et al. (2001) | the delivery stance under uncertainty |
| Scrum | Schwaber & Sutherland | sprint-based delivery |
| Kanban | David J. Anderson | flow and the experiment lane |
| INVEST | Bill Wake (2003) | story quality |
| Definition of Ready / Definition of Done | agile practice | evidence-per-clause gates |
| Earned Value Management; three-point and Monte Carlo estimation | project-management practice | probabilistic, confidence-level commitments |
| RACI | management practice | single-accountable ownership |
| Test pyramid | Mike Cohn / Martin Fowler | test-layer balance |
| CheckList behavioural testing | Ribeiro et al. (2020) | invariance / directional / minimum-functionality AI tests |
| The ML Test Score | Breck et al. (2017) | production-readiness test rubric for ML |
| Hidden Technical Debt in ML Systems | Sculley et al. (2015) | why the wrap, not the model, is the maintenance cost |
| RAGAS | open-source RAG evaluation | faithfulness / relevancy / context metrics for retrieval systems |
| Four-fifths rule (disparate impact) | US EEOC Uniform Guidelines on Employee Selection Procedures (1978) | the public basis for the gate's fairness threshold |
| OWASP Top 10 for LLM Applications | OWASP | mapping AI security risks to controls |
| C4 model | Simon Brown | the container-view contract diagram |
| Architecture Decision Records | Michael Nygard | logging a decision and what it costs |

## Run & Sustain (deploy, observe, enable, decommission)

| Framework | Canonical source | Used here for |
|---|---|---|
| Continuous Delivery; feature flags | Humble & Farley (2010) | deploy vs release vs rollout |
| Deployment strategies (blue-green, canary, shadow, ring) | established release practice | the safe rollout path |
| DORA metrics | Forsgren, Humble & Kim, "Accelerate" (2018) | delivery-performance signals |
| Google SRE (SLI/SLO/SLA, blameless postmortems) | Google (2016) | three-layer observability and incident review |
| ITIL 4 | Axelos | service-management and tiered support |
| Kirkpatrick four levels | Donald Kirkpatrick | measuring training at behaviour and results, not satisfaction |
| Diffusion of Innovations | Everett Rogers | adoption-curve personas |
| ADKAR | Prosci | the change-management model |
| Train-the-trainer | established enablement method | scaling enablement through local champions |
| Westrum organizational typology | Ron Westrum | culture as a predictor of delivery and safety outcomes |
| Psychological safety | Amy Edmondson; Google Project Aristotle | the human substrate under quality and risk-reporting |
