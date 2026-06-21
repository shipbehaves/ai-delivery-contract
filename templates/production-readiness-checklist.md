# Production-readiness checklist

The go-live gate for the Run & Sustain band. This is the checklist the accountable owner signs before users see an AI system in production. It is not a launch ceremony; it is the moment the contract is tested in the open. Go-live is the start of the work, not the end of it, so this gate is about whether the system can be run, watched, and pulled back, not only whether it passed its evals.

This checklist sits at the gate between Build (C) and Run & Sustain (D) in [`THE-CONTRACT.md`](../THE-CONTRACT.md). It assumes the Build-band gate has already passed: the definition of done is met with evidence and the CI eval gate clears every pre-registered threshold (see [`docs/bands/build.md`](../docs/bands/build.md) for the runnable gate). This gate adds what the eval gate cannot prove on its own: that the system is operable, recoverable, governed, and owned in production.

## How to use it

Each item below carries three things: what must be true, the evidence that proves it (the artifact, test result, or signed record, with a location and a date), and the role accountable for it. This is the spine's evidence-or-it-didn't-happen rule applied to launch: an item is ticked only when the evidence exists. An unmet item is not a blank box to fill in later. It is an explicit risk that is either fixed before go-live or recorded as an approved exception with a named owner, a written rationale, and an expiry date.

Accountability is singular. Each item names one role, never a team. "Contributes" is shared; "accountable" is not.

The role names below are generic so the checklist travels across organisations. Map them to your own titles once, in the AI register entry, and keep the mapping stable.

## The checklist

### Monitoring and alerting

- [ ] **Monitoring dashboards built and tested with real signals.** All three observability layers are live and have shown real data: system health (latency, error rate, throughput), model behaviour (drift, quality on sampled production traffic, fairness), and business KPIs. "Tested" means each panel has been driven by an injected or replayed signal and shown to move, not merely deployed. A dashboard nobody has watched move is decoration.
  - *Evidence:* dashboard links, plus a recorded test where a known signal produced the expected panel response, dated.
  - *Owner:* service owner.

- [ ] **Alerting wired and on-call assigned.** Every metric that can break the service has a threshold and an alert, and every alert routes to a named on-call rotation that has acknowledged the assignment. Alerts have been fired in test and reached a human. An alert with no owner is a log line.
  - *Evidence:* alert-rule definitions, the on-call schedule with named people, and a test-fire record showing acknowledgement, dated.
  - *Owner:* service owner.

### Recovery

- [ ] **Rollback plan authored and tested, not just authored.** A written rollback plan exists with four parts: the trigger (the specific condition that arms it), the action (the steps to revert), the owner (one named person who can execute it), and the time (the target to restore service). It has been rehearsed at least once against the production-shaped environment, and the rehearsal restored a known-good state inside the target time. This is the control against the big-bang-go-live failure. A plan that has never been run is a hope.
  - *Evidence:* the rollback plan with trigger, action, owner, and time, plus a dated rehearsal record showing it worked.
  - *Owner:* service owner.

### Data and dependencies

- [ ] **Data and ingestion pipeline tested end to end.** The pipeline that feeds the system in production (ingestion, transformation, indexing or retrieval, refresh) has been run on production-shaped data and verified. Where the system retrieves context, retrieval returns correct, permission-aware, citable results, and a refresh completes without taking the service down. The data has a named owner, carried forward from the Discover & Scope band.
  - *Evidence:* a pipeline test run on production-shaped data with results, the named data owner, and a verified refresh, dated.
  - *Owner:* data owner.

- [ ] **External dependencies tested in staging.** Every external dependency the system calls (model provider, retrieval backends, identity, downstream services) has been exercised in a staging environment that matches production, including its failure modes: timeout, rate limit, and outage. The system degrades the way it is designed to, not in an undefined way. The model itself is the most replaceable of these; pin its version and treat a provider model change as a governance trigger, not a silent update.
  - *Evidence:* staging test results per dependency, including induced-failure behaviour and the pinned model version, dated.
  - *Owner:* delivery lead.

### User-facing safety

- [ ] **Error and uncertainty UX reviewed.** The way the system shows errors, low-confidence output, refusals, and "I do not know" has been reviewed by someone accountable for the user experience. Probabilistic output is designed for trust-and-verify: the interface does not present a guess as a fact, and a failure tells the user what to do next. This is part of the control against workslop, output that looks right and quietly shifts cleanup labour onto the user.
  - *Evidence:* a UX review record covering error, uncertainty, and refusal states, with sign-off, dated.
  - *Owner:* product owner.

### Governance and compliance

- [ ] **Compliance sign-off in the jurisdiction slot.** The applicable legal and risk obligations have been assessed and signed off for the region the system operates in. At minimum this is a risk classification (the system's risk tier under the relevant AI regulation) and a privacy assessment (a data-protection impact assessment where personal data is involved). The jurisdiction slot is swappable: name the specific regime that applies, for example the EU AI Act for risk tiering and GDPR for privacy in a European deployment, and substitute the regional equivalents elsewhere. The role of the system (provider or deployer) is named, because it changes the obligations.
  - *Evidence:* the signed risk classification and privacy assessment for the operating jurisdiction, the named provider-or-deployer role, dated.
  - *Owner:* compliance or data-protection owner (accountable); business owner co-signs.

- [ ] **Human oversight and escalation path defined and exercised.** A specific person can approve, override, or stop the system, with documented triggers for when they must act. The escalation path from a frontline issue to that authority is written down and has been walked through at least once. Oversight is a mechanism with the standing to say no, not a name on a form. This is the control against rubber-stamp oversight.
  - *Evidence:* the oversight design (who can stop it, on what triggers), the escalation path, and a record of a walkthrough, dated.
  - *Owner:* business owner.

- [ ] **Cost caps set and enforced.** Per-principal or per-system cost caps are configured in the observability layer, with a defined action when a cap is approached or breached (alert, throttle, or stop). The cap has been tested by driving usage toward it. This is the control against cost runaway, which on a usage-priced model is a production incident, not a billing surprise.
  - *Evidence:* the configured caps, their breach action, and a test showing the action triggered, dated.
  - *Owner:* service owner.

- [ ] **AI register entry complete with evidence links.** The system has one entry in the AI register, and it is complete: purpose, risk tier, named accountable owner, the data it uses, its deployment status, and links to the evidence for every item on this checklist. If it is not in the register, it does not exist. The register is the single source of truth that everything above resolves to.
  - *Evidence:* the register entry with all fields populated and the evidence links resolving, dated.
  - *Owner:* the accountable owner for the system.

- [ ] **Decommission and retention plan recorded.** End-of-life is planned before go-live, not improvised at sunset. A decommission runbook exists: how access is revoked, how data is deleted or archived under the retention policy, how the audit trail is preserved, and how the register entry is closed. Recording it now is cheap; reconstructing it under pressure later is not. Most lifecycle gates stop at launch; this one names the exit.
  - *Evidence:* the decommission runbook and the data-retention decision, recorded in or linked from the register entry, dated.
  - *Owner:* the accountable owner for the system.

### The decision

- [ ] **Business owner approval.** The owner who will live with the outcome has reviewed the evidence above and signed the decision to go live. This signature is the gate. It is not a formality on top of the checklist; it is the point at which one named person accepts that the system is fit to run and that they are answerable for it. Accountability is non-transferable: the work can be delegated, the answer cannot.
  - *Evidence:* the signed go-live decision referencing this completed checklist, dated.
  - *Owner:* business owner (accountable).

## After the tick

Passing this gate is the start of Run & Sustain, not the close of delivery. The same discipline continues: a hypercare period with a clear exit, periodic governance review of the register entry, honest adoption measurement (task-level value and real use, not licences or a satisfaction score), and a clean decommission at end-of-life. The checklist proves the system can be launched. The band proves it stays worth running.

## What this is built on

This checklist is a synthesis, not a reproduction of any organisation's internal instrument. It draws on public sources named in [`FRAMEWORKS.md`](../FRAMEWORKS.md): the staged-rollout and rollback discipline of continuous delivery (Humble and Farley); production-readiness testing for machine-learning systems (the ML Test Score, Breck et al., 2017); three-layer observability, on-call, and blameless review from Google's site-reliability practice; the NIST AI Risk Management Framework and ISO/IEC 42001 for the governance spine and the stop-the-system requirement; the EU AI Act and GDPR as the worked example in the swappable jurisdiction slot, with the provider-versus-deployer role model; and the OWASP Top 10 for LLM Applications for the production hardening that the build and runtime controls carry. The conjunction (operability, recovery, governance, and singular ownership held in one gate) is the contribution.

> This is an educational reference, not legal advice. The jurisdiction-slot items, in particular the risk classification and privacy assessment, require review by qualified legal and compliance professionals for your region and use before a regulated-industry go-live.
