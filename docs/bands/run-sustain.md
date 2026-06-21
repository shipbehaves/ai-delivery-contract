# Band D: Run & Sustain

*Ship safely, keep it alive, prove its value, and retire it cleanly.* This is the band that contains the runtime system, and it is where adoption is won or lost. The deliverable is not go-live. Go-live is the start.

Most lifecycle references end at launch. This one treats Run & Sustain as the longest and most expensive band, because that is what it is: you build once and you run forever. The work here is not finishing a project. It is operating a service, proving it still earns its place, and eventually retiring it without leaving a mess. This doc expands the "D. Run & Sustain" section of [`THE-CONTRACT.md`](../../THE-CONTRACT.md).

## 1. The runtime system as one band

The entire request path of a single model call is one band of the lifecycle, not the whole picture. That is a deliberate stance. The model is the replaceable box in the middle, and almost everything that makes the system trustworthy is the contract around it.

A regulated, deeply zoomed worked-example of exactly this band is published separately as [`regulated-llm-architecture`](https://github.com/shipbehaves/regulated-llm-architecture). This reference does not re-describe its internals. The summary contract it implements:

- A **gateway** with a version-pinned model and a **kill switch** that a named human can arm.
- **Permission-aware retrieval** that filters context by the caller's entitlements before it ranks, with mandatory citations.
- **Two-sided guardrails** (input and output) that **fail closed**: when a check cannot run, the safe default is to refuse, not to pass.
- **Identity and least-privilege access**, so the system can only do what the caller is allowed to do.
- **In-production sampled evaluation**, because a gate that only runs in CI cannot see live drift.
- **Observability** with one correlation id per request and per-principal **cost caps**.
- An append-only, **tamper-evident audit trail**, so any decision can be reconstructed later.

Treat that repository as the component-level zoom. This band treats it as a single deliverable: the runtime system exists and meets that contract, or go-live does not pass.

## 2. Deploy, release, rollout: three distinct questions

The most common operational confusion is collapsing three different decisions into one word. Separate the vocabulary:

- **Deploy** is technical: the new code is running in the production environment. No user can necessarily see it yet.
- **Release** is the visibility decision: the feature is switched on for some users. Feature flags make this independent of deployment.
- **Rollout** is the question of audience: to whom, and how fast.

Deployment is also two integration problems, not one. Technical integration (systems, data, identity) is the obvious half. Organisational integration (people, process, ownership) is the half that actually fails, and it belongs to Band D's enable-and-support work below.

The safe rollout path is staged, in order of increasing blast radius:

1. **Shadow.** The system runs against real traffic but its output is not acted on. You compare it to the current path and measure quietly.
2. **Canary or pilot.** A small, named first audience uses it for real, with heightened observation.
3. **Phased waves.** Expand by cohort, with a hold-and-evaluate point between each wave.

**Big-bang go-live is the anti-pattern**: switching every user onto the new system at once, with no shadow, no canary, and nothing rehearsed to fall back to. The control is the staged path plus a **rollback plan that is authored and tested before go-live**, not sketched after the incident starts. A rollback plan names its trigger, its action, its owner (with a time-to-act), and carries evidence that it has actually been exercised. An untested rollback is a hope, not a control. See [`../../templates/release-strategy-selector.md`](../../templates/release-strategy-selector.md) for choosing a strategy by first-audience, blast radius, and rollback cost.

## 3. Three-layer observability

You cannot operate what you cannot see, and an AI system fails in ways classic monitoring misses. Observe on three layers, and give every metric a threshold and a paged owner. A metric with no threshold is a chart nobody reads; a threshold with no owner is an alarm nobody answers.

- **System health.** Latency, error rate, availability, throughput, saturation. Familiar SRE territory, with explicit service-level objectives. Example threshold: p95 latency under the contracted budget; breach pages the service owner.
- **Model behaviour in production.** Quality, **drift**, and **fairness measured on live traffic**, not just at the gate. Input and output distributions move, and a model that passed its fairness check at build time can develop a disparate outcome in production. Example thresholds: sampled in-production faithfulness above its registered floor; selection-rate parity across protected groups holding the four-fifths rule (US EEOC). A sustained breach pages the model owner and can arm the kill switch.
- **Business KPIs.** Does the thing still create the value its business case promised? Task-completion rate, time saved per task, override rate, deflection. Example threshold: task-level value above the floor the business case committed to; breach pages the service owner and triggers a review back to Band B.

Sustained failure on any layer is itself a trigger. Blameless root-cause analysis (the Five Whys lineage) feeds findings back to the model, data, or process owner. This is the operational face of NIST AI RMF's Manage function and ISO/IEC 42001's monitoring clauses.

## 4. Enable and support: adoption is the deliverable

A perfect system that nobody uses, or that quietly creates more work than it removes, has produced nothing. Adoption is the deliverable, and it is engineered, not hoped for.

- **Budget change management up front.** Treat enablement as a funded line in the business case, not a leftover. Underfunding the human side is the most reliable way to strand a working system.
- **Train the trainers and seed champions.** Scale capability through local trainers and embedded champions rather than one central team. Design training against an explicit learning model and evaluate it at the level that matters: not whether people enjoyed the session (Kirkpatrick Level 1) but whether behaviour and results changed (Levels 3 and 4).
- **Run tiered support.** Self-service and documentation absorb the most volume at the front; named humans handle escalation. Keep a living support playbook with an owner and a review cadence.
- **Measure honestly.** Track active use and task-level value, not licences provisioned or a satisfaction smile sheet. Use a change model to read the curve: Rogers' diffusion of innovations (the adoption S-curve, from innovators to laggards) tells you where a cohort sits, and ADKAR (awareness, desire, knowledge, ability, reinforcement) tells you which stage a stalled adopter is stuck on.

## 5. Decommission as a first-class governed stage

End-of-life is a stage, not an afterthought. A system that is switched off but never properly retired leaves live credentials, undeleted data, and an open register entry that lies about reality. The decommission runbook:

- **Revoke access.** Identities, keys, service accounts, and integrations are withdrawn under least-privilege.
- **Delete or archive data under the retention policy.** What must go, goes; what must be kept (often for legal or audit reasons under GDPR or sector rules) is archived deliberately, not abandoned.
- **Preserve the audit trail.** The append-only history outlives the system. You may need to reconstruct a past decision long after the model is gone.
- **Close the register entry.** Mark the system retired in the AI register, with the date and the accountable sign-off. If it is not closed in the register, it is not retired.

## Band gate and owner

| Contract | |
|---|---|
| **Must exist** | the runtime system (per the worked-example contract); a release plan with a safe rollout strategy and a pre-authored, tested rollback; three-layer observability with thresholds and paged owners; a funded change-management and support plan with honest adoption metrics; a decommission runbook |
| **Gate to pass** | **go-live readiness** (the [production-readiness checklist](../../templates/production-readiness-checklist.md)), then ongoing: **hypercare exit** (the system holds without the launch war-room), **periodic governance review** (the register entry re-verified at least annually), and a **clean decommission** at end-of-life |
| **Owner** | the service owner who runs it; support and adoption owned by named champions; the accountable owner signs go-live and decommission. One name, never two. |

The gate is not a single event. It is a sequence: ready to launch, then proven stable enough to stand down hypercare, then reviewed on a cadence, then retired cleanly. The runnable eval gate that protects this band against weakening changes lives in [`build.md`](./build.md); this band consumes it (in CI and as in-production sampling) rather than redefining it.

## Anti-patterns

> **Big-bang go-live.** Switching all users on at once with no shadow, no canary, and no rehearsed rollback. The control is the staged rollout and the rollback authored and tested before launch.

> **Rubber-stamp HITL.** A human-in-the-loop who approves everything because they have no time, no signal, and no authority to refuse. Oversight that cannot say no is not oversight. The control is a real approve/override/stop mechanism with documented triggers and the standing to use them.

> **Workslop.** AI that shifts hidden labour onto users (quietly cleaning up plausible-but-wrong output) while the dashboard reports healthy adoption. The control is task-level value measurement, which catches the gap between usage and outcome.

> **Vanity adoption metrics.** Reporting licences sold, logins, or a satisfaction score as if they were value. The control is measuring real, repeated use and the task-level outcome the business case promised, evaluated at Kirkpatrick's behaviour-and-results levels, not the smile sheet.
