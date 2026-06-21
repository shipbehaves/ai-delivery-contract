# Band B: Decide & Specify

*Choose what to build first, justify it against the whole life of the system, and specify it precisely enough to build and to test.*

This band sits between a passed reality check (Band A) and a funded build (Band C). It is where most AI portfolios quietly fail: not because the wrong model was chosen, but because the case for building was never made at the altitude that survives contact with production cost, and because the requirements were never written in a form you could fail. This document expands the "B. Decide & Specify" section of [`THE-CONTRACT.md`](../../THE-CONTRACT.md).

## 1. Prioritize, and make the call auditable

You will always have more candidate use cases than you can fund. Prioritization is the act of spending attention deliberately rather than by whoever lobbied last.

Use two lenses, and reconcile them rather than picking one.

- **Value versus effort.** A 2x2 that sorts candidates into quick wins (high value, low effort), strategic bets (high value, high effort), fill-ins (low value, low effort), and the things you should not do (low value, high effort). It is fast and legible to a steering group.
- **Impact times confidence, over effort.** The same intuition made arithmetic: a candidate's expected value is its impact discounted by how sure you are it will land, divided by what it costs to find out. This lens is honest about uncertainty in a way the quadrant is not, because it forces a confidence number onto the table.

Run both. When they disagree, the disagreement is the finding. A use case that looks like a quick win on the quadrant but scores low on confidence is telling you that you do not yet understand the effort, which is itself a prioritization signal. Heavier portfolio methods (MoSCoW, RICE, WSJF) are compatible refinements, not replacements; the two-lens reconciliation is the floor.

Two outcomes are first-class, auditable results, not failures to record quietly:

- **Defer.** The case is real but the timing, the data, or the dependency is not. Record why, and the condition that would revive it.
- **Eliminate.** The case does not justify itself and should be removed from the backlog so it stops consuming attention. Record the reason so it is not re-proposed every quarter.

Fund a **phased roadmap**, not a single bet: quick wins first to build credibility and pay for the program, then strategic bets, then scale. Designing for scale from the start is what keeps a use case from becoming a demo that cannot survive real load, real cost, and real users.

## 2. The whole-life business case

The single most common costing error in AI is to price the build and ignore the run. Build cost is a fraction of the cost of ownership. Inference is metered, monitoring is continuous, retraining recurs, human-in-the-loop review is staffed, and decommissioning has its own bill. You **build once and run forever**, so cost the forever.

A defensible case carries one-time build line items (data acquisition and labeling, engineering, evaluation) against recurring run line items (per-call inference, observability, retraining triggers, oversight staffing, support) and weighs both against the returns over the system's life, not against go-live. This is the standard lifecycle-cost discipline from classical project management, applied honestly to a probabilistic system whose operational tail does not terminate. Where the estimate is uncertain, commit at a confidence level (for example a P80 figure) rather than a single point number, and say so.

## 3. The AI requirements spec

A requirements artifact for an AI system is not a classic software PRD with a model bolted on. Four things that are implicit or absent in conventional specs are promoted here to **first-class sections**:

- **Data.** Sources, ownership, lineage, licensing, the right to use it, and what "fit" means for this use case. The data owner from Band A is named here.
- **Labels.** How ground truth is produced, by whom, and at what agreement between annotators. A golden dataset with low inter-annotator agreement is not ground truth; it is noise with a schema.
- **Model behaviour.** What the system must do, must refuse, and must never do, written as testable statements ("the system shall ... when ...") rather than aspirations.
- **Monitoring.** What you will watch in production, with thresholds and an owner, specified before the build rather than after the first incident.

**Acceptance criteria are falsifiable.** If you cannot state the condition under which a criterion fails, it is not a criterion. Each behavioural metric maps to a threshold, an evaluator type (human evaluation, an LLM-as-judge with a measured human-agreement rate, or a code-based check), and a rationale, scored against a **golden dataset** that is curated, versioned, and costed like any other deliverable. The eval gate that enforces these thresholds in CI lives in Band C; this band is where the thresholds are agreed and written down (see [`build.md`](./build.md) for the runnable gate).

**Hard versus soft release gates.** Hard gates block the ship automatically: accuracy below the bar, hallucination over tolerance, any leak of protected data, a missing compliance sign-off. Soft gates are tracked, not blocking; a named owner must justify and document any decision to ship past one. The split keeps the binary, non-negotiable conditions separate from the judgment calls, so neither gets quietly traded away under schedule pressure.

**Assumptions are logged as risks.** Every assumption the case rests on ("the data will be clean enough", "users will trust an advisory output", "the API tier will hold the load") becomes an entry with an owner and a validation gate: a named point at which it will be tested and either confirmed or escalated. An unvalidated assumption is an unowned risk. Record them in [`../../templates/assumptions-log.md`](../../templates/assumptions-log.md), and carry the production-readiness items the spec implies forward via [`../../templates/production-readiness-checklist.md`](../../templates/production-readiness-checklist.md).

The spec is a living, version-controlled document, re-approved at every gate, not a sign-once artifact.

## The gate, and the owner

| Contract | |
|---|---|
| **Must exist** | a scored, reconciled priority list with defer and eliminate recorded; a whole-life business case (build and run, costed against returns over the system's life); a requirements spec with data, labels, model behaviour, and monitoring as first-class sections, falsifiable acceptance criteria tied to a golden dataset, hard and soft release gates, and assumptions logged as risks with owners and validation gates |
| **Gate to pass** | the strong-case decision: the value is justified against whole-life cost, the spec is testable, and scope is signed and under change control |
| **Owner** | the product owner, accountable for the priority call and the spec |

Scope under change control means a signed baseline plus a documented amendment process. Deliberate, governed sharpening of scope is fine; unmanaged expansion is scope creep, and the difference is whether the change was decided and recorded by the owner or absorbed silently.

## Anti-patterns

> **Pilot purgatory.** A drawer full of demos that never reach production because the case for scale and for run cost was never made. The control is the whole-life business case and a roadmap funded all the way to scale, not just to the pilot.

> **Untestable requirements.** Acceptance criteria you cannot fail ("the assistant should be helpful and accurate"). The control is falsifiability tied to a golden dataset: a metric, a threshold, an evaluator, and a rationale.

> **Success theatre.** Declaring victory on vanity metrics (licences sold, demos given, a satisfaction smile sheet) instead of the value the case promised. The control is to define success at the level that matters (KPI movement, durable advantage) in the spec, and to commit to measuring it in Band D, not to celebrate go-live as the outcome.
