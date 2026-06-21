# The contract

The reference, at the altitude where teams agree. An architecture diagram is a contract between teams about
what exists, what does not, and where responsibility lives. This document draws that contract for the whole
delivery lifecycle of an AI solution, then zooms in where the responsibility is hardest to place.

The thesis it serves: **AI value is a lifecycle property, not a model property.** Value is created or
destroyed at every stage from data to decommission, and governance is the thread that runs through all of
them, not a gate at the end. The model is the easy, replaceable part.

---

## The one page

Four delivery bands, left to right, with a governance and trustworthy-AI spine running across all of them.
The runtime system, the request path of a single model call, is one band, not the whole picture.

```mermaid
flowchart LR
  subgraph SPINE["GOVERNANCE & TRUSTWORTHY-AI SPINE (cross-cutting, every band)"]
    direction LR
    G1["AI register<br/>(one entry per system,<br/>risk tier + owner)"]
    G2["evidence-or-it-<br/>didn't-happen"]
    G3["jurisdiction slot<br/>(swap per region)"]
    G4["human oversight<br/>approve / override / stop"]
  end
  A["A. DISCOVER & SCOPE<br/><br/>opportunity + timing<br/>process fit<br/>data suitability"]
  B["B. DECIDE & SPECIFY<br/><br/>prioritize + business case<br/>requirements / PRD"]
  C["C. BUILD<br/><br/>delivery engine<br/>build-craft<br/>quality + eval gate<br/>risk register"]
  D["D. RUN & SUSTAIN<br/><br/>the runtime system<br/>deploy + release<br/>observe<br/>enable + support<br/>decommission"]
  SPINE -.governs.-> A
  A -->|"gate: pre-AI<br/>reality check;<br/>data ready"| B
  B -->|"gate: strong-case<br/>decision;<br/>signed scope"| C
  C -->|"gate: definition<br/>of done;<br/>eval gate passes"| D
  D -->|"gate: go-live<br/>readiness;<br/>then decommission"| END["value, sustained<br/>and provable"]
```

Each arrow is a **gate**: work does not pass to the next band until the named condition is met and the
evidence exists. Each band has a **single accountable owner**. The bands are concurrent steering tracks, not
strictly sequential phases; a system in Run can send a discovery back to Decide. What follows reads the
contract band by band: what must exist, the gate, and who owns it.

---

## A. Discover & Scope

*Decide what to build, whether it is feasible, and whether the data is fit, before committing budget.*

The cheapest place to kill a bad AI idea is here. Most of the failures attributed to models are really
failures to ask, before building, whether the problem is real, whether the process is ready, and whether the
data can carry the weight. Three questions, in order:

- **Opportunity and timing.** Is this worth doing, and is now the time? Scout the field, place the idea on a
  maturity curve, and write a four-part opportunity statement (who, what pain, what change, how measured).
  Decide build-versus-buy reuse-first: most needs are met by adapting something that exists, not building
  from scratch.
- **Process fit.** Where does AI actually belong in the workflow, and what must be fixed first? Map the
  current state before choosing any tool. The reengineering lesson applies in full: do not pave the cow
  paths. Automating a broken process makes it fail faster. Decide, per step, whether to eliminate, simplify,
  automate, augment, or leave alone. **The model is chosen last.**
- **Data suitability.** Is the data fit, and who owns it? Score readiness on a ladder and check quality on
  named dimensions (completeness, accuracy, consistency, timeliness, uniqueness, conformity) before
  committing. There is a third readiness most teams forget: **decision readiness**, who will act on the
  output, and are they allowed to.

| Contract | |
|---|---|
| **Must exist** | opportunity statement; current-state process map with a redesign decision per step; a data-readiness and data-quality assessment with a named data owner |
| **Gate to pass** | the pre-AI reality check: the problem is real, the process is ready (or being fixed first), the data clears the readiness bar, and a human is accountable for acting on the output |
| **Owner** | the business owner who will live with the outcome (not the build team) |

> **Anti-pattern: paving the cow paths.** Wrapping AI around a process that is already broken. The control
> is the current-state map and the explicit redesign decision before any tool is chosen.

---

## B. Decide & Specify

*Choose what to build first, justify it, and specify it precisely enough to build and to test.*

- **Prioritize and justify.** Score candidates on two lenses and reconcile them: value-versus-effort, and
  impact-times-confidence-over-effort. Fund a phased roadmap (quick wins, then strategic bets, then scale),
  and treat *defer* and *eliminate* as first-class, auditable outcomes. The business case is whole-life:
  build cost is a fraction of run cost. Build once, run forever.
- **Specify.** The requirements artifact for an AI system is not a classic software spec. It promotes
  **data, labels, model behaviour, and monitoring to first-class sections**. Acceptance criteria are
  falsifiable and tied to a golden dataset. Release gates are split into hard (must pass to ship) and soft
  (tracked, not blocking). Assumptions are logged as risks, each with an owner and a validation gate.

| Contract | |
|---|---|
| **Must exist** | a scored, reconciled priority list with defer/eliminate recorded; a whole-life business case; a requirements spec with data/labels/behaviour/monitoring as first-class sections, falsifiable acceptance criteria, a golden dataset, and hard/soft release gates |
| **Gate to pass** | the strong-case decision: the value is justified against whole-life cost, the spec is testable, and scope is signed and under change control |
| **Owner** | the product owner, accountable for the priority call and the spec |

> **Anti-pattern: pilot purgatory.** A drawer full of demos that never reach production because the case was
> never made for scale or for run cost. The control is the whole-life business case and a roadmap that funds
> the path to scale, not just the pilot.

---

## C. Build

*Deliver under uncertainty, prove quality continuously, and carry risk as a first-class workstream.* This is
one of the two bands this reference treats in depth.

- **Delivery engine.** AI work is research-shaped: the scope is the variable, not the deadline. Run agile
  with an experiment lane that can return a *killed* verdict, AI-specific story fields (data source, model
  version, eval threshold, where the human is in the loop), and a definition of done whose every clause has
  a named owner and produceable evidence. Wrap it with just enough classical control (estimate
  probabilistically, commit at a confidence level, not a point number).
- **Build-craft.** How the behaviour is actually constructed (prompting, retrieval, tool use, fine-tuning)
  is a real engineering discipline, but it is a *supporting* toolkit here, not the spine. It feeds the spec
  (what good looks like), the eval gate (the acceptance categories), and runtime governance (decoding
  settings as a reliability and cost lever).
- **Quality and the eval gate.** Quality is a continuous discipline gated onto delivery, not a phase at the
  end. Test across the standard quality dimensions plus the AI-specific ones (fairness, robustness,
  transparency, data quality). The load-bearing mechanism is the **eval gate wired into CI**: a golden
  dataset scored against **pre-registered thresholds**, decided before the run and committed in version
  control, scored per category rather than as one averaged number. A change that drops any category below
  its bar cannot merge. This repo ships a runnable one (see [`docs/bands/build.md`](./docs/bands/build.md)).
- **Risk.** A living register, each risk phrased as *if cause, then event, resulting in impact*, scored on
  likelihood times impact, assigned a single named owner, and given one of four responses (avoid, transfer,
  mitigate, accept) with a dated action. The AI-specific security risks (the OWASP Top 10 for LLM
  applications, and the agent-specific risks) each map to a control. A risk unreviewed for a month is a
  governance failure, not a stale ticket.

| Contract | |
|---|---|
| **Must exist** | an agile backlog with AI story fields and a kill lane; a definition of done with evidence per clause; a CI-wired eval gate over a golden dataset with pre-registered, per-category thresholds; a living risk register with single owners and dated responses |
| **Gate to pass** | definition of done met with evidence, and the eval gate passes every pre-registered threshold |
| **Owner** | the delivery lead for the build; the quality owner for the gate; one named owner per risk |

> **Anti-pattern: gate erosion.** Lowering a threshold after a failing run so the change can ship. The
> control is that thresholds are pre-registered and version-controlled; changing one is itself a reviewed,
> attributable change, not a quiet edit.

---

## D. Run & Sustain

*Ship safely, keep it alive, prove its value, and retire it cleanly.* This band contains the runtime system,
and it is where adoption is won or lost. The deliverable is not go-live; go-live is the start.

- **The runtime system.** The request path of a single model call: gateway with a version-pinned model and a
  kill switch, permission-aware retrieval with mandatory citations, two-sided guardrails that fail closed,
  identity and least-privilege access, in-production sampled evaluation, observability with one correlation
  id and cost caps, and an append-only, tamper-evident audit trail. A deep, regulated worked-example of
  exactly this band is published as
  [`regulated-llm-architecture`](https://github.com/shipbehaves/regulated-llm-architecture). This reference
  treats it as one band; that one zooms all the way in on it for one sector.
- **Deploy and release.** Deployment is two problems, not one: technical (systems) integration and
  organisational (people and process) integration. Separate the vocabulary: *deploy* (the code is running),
  *release* (users can see it), *rollout* (to whom, how fast). Prefer a safe path: shadow, then canary or
  pilot, then phased waves. Author the rollback plan, with a tested trigger and a named owner, before go-live.
- **Observe.** Three layers: system health, model behaviour (drift, quality, fairness in production), and
  business KPIs. Each metric has a threshold and an owner who is paged. Sustained failure can arm the kill
  switch.
- **Enable and support.** Adoption is the deliverable. Budget change management up front. Train the trainers
  and seed local champions. Run tiered support and a living support playbook. Measure adoption honestly
  (active use and task-level value), not licences sold or a satisfaction smile sheet.
- **Decommission.** End-of-life is a governed stage, not an afterthought: revoke access, delete or archive
  data under the retention policy, preserve the audit trail, and close the register entry. Most lifecycle
  references stop at go-live; this one closes the loop.

| Contract | |
|---|---|
| **Must exist** | the runtime system (per the worked-example contract); a release plan with a safe rollout strategy and a pre-authored, tested rollback; three-layer observability with paged owners; a change-management and support plan with adoption metrics; a decommission runbook |
| **Gate to pass** | go-live readiness (the production-readiness checklist), then ongoing: hypercare exit, periodic governance review, and a clean decommission at end-of-life |
| **Owner** | the service owner who runs it; support and adoption owned by named champions; the accountable owner signs go-live and decommission |

> **Anti-pattern: big-bang go-live.** Switching all users onto a new AI system at once, with no shadow, no
> canary, and no rehearsed rollback. The control is the staged rollout and the rollback plan authored before
> launch.
>
> **Anti-pattern: workslop.** AI that shifts hidden labour onto users (cleaning up plausible-but-wrong
> output) while the dashboard shows adoption. The control is task-level value measurement, not usage counts.

---

## The governance and trustworthy-AI spine

Governance is not a band; it runs across all four. It is mostly operational, not paperwork. Four public
instruments stack cleanly and are named in [`FRAMEWORKS.md`](./FRAMEWORKS.md): a values layer, a
risk-management process, a management system, and a legal-obligations layer. On top of that stack, the spine
carries a small number of operating mechanisms that every band plugs into:

- **The AI register is the single source of truth.** One entry per AI system: purpose, risk tier, named
  owner, the data it uses, its deployment status, and links to its evidence. Reviewed at least annually. If
  it is not in the register, it does not exist.
- **Evidence-or-it-didn't-happen.** A control is satisfied only when produceable evidence exists (a
  document, a test result, a signed approval, with a location and a date). An unmet control is an explicit
  risk: fixed before the next gate, or recorded as an approved exception with an owner, a rationale, and an
  expiry date.
- **The jurisdiction slot is swappable.** The neutral core (a risk process plus a management system) is
  industry- and region-independent. Specific legal mappings (a regional AI law, a privacy regime, a sector
  rule) plug into a labelled slot. Swapping the region does not change the architecture.
- **Roles are explicit.** Who is the provider of the system and who is the deployer changes the obligations,
  and a deployer who rebrands or substantially modifies a system can become a provider. Name the role.
- **Human oversight is a mechanism, not a sentiment.** A specific person can approve, override, or stop, with
  documented triggers for when they must. Accountability is non-transferable: you can outsource the work,
  never the answerability.

> **Anti-pattern: rubber-stamp oversight.** A human-in-the-loop who approves everything because they have no
> time, no signal, and no authority to say no. The control is a real override-and-stop mechanism with
> triggers and the standing to use them.
>
> **Anti-pattern: two means zero.** Naming two accountable owners for one thing, which guarantees neither
> owns it. Every deliverable and every risk has exactly one accountable name.

---

## The C4 zoom: the contract made concrete

The lifecycle contract above is the wide view. To show the altitude works, here is the container view of one
neutral worked example, the HR advisory assistant this repo's gate scores. This is the kind of diagram a team
must be able to draw on a whiteboard: the containers that exist, the boundaries between them, and where
responsibility lives.

```mermaid
flowchart TB
  user(["Reviewer<br/>(human, accountable)"])
  subgraph SYS["Advisory assistant (one AI system in the register)"]
    gw["Gateway<br/>version-pinned model, kill switch"]
    inp["Input guard<br/>injection + scope, fail closed"]
    ret["Policy retrieval<br/>permission-aware, cited"]
    model["Model<br/>(replaceable box)"]
    outp["Output guard<br/>grounding + PII + caps, fail closed"]
    audit[("Audit trail<br/>append-only")]
  end
  gate["Eval gate (CI)<br/>pre-registered thresholds<br/>incl. fairness"]
  reg[("AI register<br/>+ evidence")]
  user --> gw --> inp --> ret --> model --> outp --> user
  gw -. every step .-> audit
  gate -. blocks a weakening change .-> SYS
  SYS -. one entry .-> reg
```

The model sits in the middle as one replaceable box. Everything that makes the system trustworthy is the
contract around it: who may ask, what context it may use, what it may say, whether a change that weakens it
can ship, and whether you can reconstruct any decision later.

---

## Failure-mode catalogue

A reference earns trust by naming what goes wrong and which control owns it.

| Failure | Owning control | Band |
|---|---|---|
| Building on a broken process | current-state map + redesign decision before tooling | A |
| Unfit data, discovered late | data-readiness ladder + quality dimensions at the gate | A |
| Demos that never scale | whole-life business case + roadmap funded to scale | B |
| Untestable requirements | falsifiable acceptance criteria tied to a golden dataset | B |
| A change quietly weakens the system | CI eval gate, pre-registered per-category thresholds | C |
| Group-based discrimination | fairness threshold in the eval gate (four-fifths) | C |
| Prompt injection / persona override | input guard, fail closed, before any decision | C / D |
| Ungrounded answer | output grounding and citation check | C / D |
| Entitlement leak via retrieval | permission-aware retrieval, filter before rank | D |
| Cost runaway | per-principal cost caps in observability | D |
| Silent drift in production | sampled in-production evaluation, paged owner | D |
| Failed go-live with no way back | staged rollout + pre-authored, tested rollback | D |
| Adoption stalls; hidden labour grows | change management + task-level value measurement | D |
| An unprovable history | append-only, tamper-evident audit trail | spine |
| Nobody is accountable | single named owner per system, deliverable, and risk | spine |
| A control claimed but not done | evidence-or-it-didn't-happen + exception-with-expiry | spine |

---

## What this is not

Not a platform, not a product, not anyone's internal system. It is a reference design plus one runnable gate,
built on public frameworks (named and attributed in [`FRAMEWORKS.md`](./FRAMEWORKS.md)) and synthesized into
one opinionated contract. The contribution is the conjunction: the whole lifecycle held in one voice, with
governance as the through-line, the runtime drawn as one band rather than the whole story, and one idea
(governance as code, including fairness) made concrete enough to run.
