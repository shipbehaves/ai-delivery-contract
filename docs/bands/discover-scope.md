# Band A: Discover & Scope

*Decide what to build, whether it is feasible, and whether the data is fit, before committing budget.*

This is the cheapest place to kill a bad AI idea, and the most expensive place to skip. Most of the failures later blamed on a model are really failures that happened here: nobody asked whether the problem was real, whether the process was ready, or whether the data could carry the weight. The band answers three questions, in order, and refuses to let the model choice jump the queue. The model is chosen last, after the problem, the process, and the data have each earned a yes.

This chapter expands the "A. Discover & Scope" section of [`THE-CONTRACT.md`](../../THE-CONTRACT.md) into working method. Each part names the public framework behind it so the line between borrowed and synthesised stays clear.

## 1. Opportunity and timing: is this worth doing, and is now the time?

Two questions hide inside one. "Worth doing" is about value. "Now" is about maturity. A genuinely valuable idea attempted a year too early burns budget proving what a year of someone else's R&D would have given you for free.

**Place the idea on a maturity-timing curve.** Public discourse around any AI capability runs a predictable arc: an early spike of inflated expectation, a trough when reality lands, then a slope toward productive, boring use. Gartner's Hype Cycle is the canonical public version of this shape. The discipline is not naming the phase; it is mapping the phase to an action verb. An idea near the peak of inflation gets *watch and prototype cheaply*, not *fund to production*. An idea on the productivity slope, where patterns and tooling are settled, gets *build*. The output is a defensible position on timing, not a vibe.

**Write a four-part opportunity statement.** Before any tooling conversation, the opportunity has to survive being written in four parts:

- **who** has the problem (a specific role or segment, not "the business"),
- **what pain** they feel today, in their words,
- **what change** the solution would make to that pain,
- **how measured**: the single metric that would prove the change happened.

If any part is blank, the opportunity is not ready. The "how measured" line is the one teams skip and the one that later anchors the acceptance criteria in Band B. An opportunity you cannot measure is an opportunity you cannot finish.

**Decide build-versus-buy reuse-first.** The default is not "build." Order the options from cheapest to most committed: buy something that already does this, adapt something close, extend something you own, and only then build from scratch. Most real needs are met by adapting an existing capability rather than originating one. Build is the answer of last resort, justified only when reuse genuinely cannot meet the need, because build cost is a fraction of the whole-life cost you take on when you own the thing forever.

## 2. Process fit: where does AI actually belong, and what must be fixed first?

**Map the current state before choosing any tool.** You cannot place AI in a workflow you have not drawn. Map the real process as it runs today, including the workarounds and the rework, before anyone names a model or a vendor. The map is the artifact, and it is also the control: it is what makes the next decision honest.

**Do not pave the cow paths.** This is the reengineering lesson in full, from Michael Hammer's public argument that you should obliterate a broken process rather than automate it ("Reengineering Work: Don't Automate, Obliterate," HBR, 1990). Automating a broken process does not fix it; it makes it fail faster and at larger scale. AI amplifies the organisation it lands in. It does not repair it. A messy approval chain wrapped in AI is a faster messy approval chain.

**Make a redesign decision per step.** Walk the current-state map step by step and, for each step, commit to one of five verdicts before any tool is chosen:

- **eliminate** (the step adds no value; remove it),
- **simplify** (the step is real but bloated; cut it down),
- **automate** (deterministic, rule-shaped work a machine should own outright),
- **augment** (judgment-shaped work where a human stays in the loop and AI assists), or
- **leave alone** (it works; do not touch it).

Only the *automate* and *augment* verdicts are candidates for AI, and *augment* carries the human-oversight obligation from the governance spine. The model is chosen last, after this map exists and the per-step decisions are made. A team that picks a model first is solving for the demo, not the outcome.

## 3. Data suitability: is the data fit, and who owns it?

In practice, data, not models, is the most common source of AI failure, and unfit data discovered late is the most expensive class of late discovery. Two checks plus one most teams forget.

**Score readiness on a ladder.** Use a graded readiness ladder, in the spirit of Neil Lawrence's public Data Readiness Levels (2017): from "data is asserted to exist somewhere" at the bottom, through "data is accessible, documented, and understood," up to "data is validated and fit for production use." The ladder turns a binary, optimistic "we have the data" into an honest position on a scale, with a named threshold the work must clear before it passes the gate.

**Check the six data-quality dimensions.** Readiness is a position; quality is a measurement. Assess the candidate data on six named dimensions before committing:

- **completeness** (are required values present?),
- **accuracy** (do values match reality?),
- **consistency** (do values agree across sources?),
- **timeliness** (is the data current enough for the decision?),
- **uniqueness** (are records free of duplication?),
- **conformity** (do values match the expected format and rules?).

Run this with [`../../templates/data-quality-checklist.md`](../../templates/data-quality-checklist.md) and record a named data owner per source. Data with no owner has no one to ask when it drifts.

**Check decision readiness.** This is the readiness most teams miss. Beyond "is the data ready" and "is the process ready," ask: when the system produces an output, **who acts on it, and are they allowed to?** A correct prediction nobody is authorised to act on, or a recommendation that lands on a desk with no decision rights, is wasted compute. Name the human who consumes the output, confirm they have the authority to act, and confirm a path exists for them to approve, override, or stop. Decision readiness connects this band to the human-oversight mechanism in the governance spine: oversight is only real if someone with standing is on the receiving end.

## The gate and the owner

Work does not pass to Band B until the **pre-AI reality check** holds, and the evidence exists:

1. the problem is real (a complete four-part opportunity statement with a measurable outcome),
2. the process is ready, or is being fixed first (a current-state map with an explicit redesign decision per step),
3. the data clears the readiness bar (a readiness-and-quality assessment against the six dimensions, with a named data owner), and
4. a human is accountable for acting on the output (decision readiness confirmed).

Per the governance spine, "ready" means evidence exists, not that someone is confident. The new system gets one entry in the AI register at this point, with a provisional risk tier and a named owner, using [`../../templates/ai-system-register.md`](../../templates/ai-system-register.md). If it is not in the register, it does not exist.

**Owner:** the business owner who will live with the outcome, not the build team. The people who will run the process and answer for the result own the decision to proceed. Accountability is singular and non-transferable. (The single runnable gate this repo ships is the eval gate in Band C; see [`build.md`](./build.md). This band's gate is a reasoning gate, not a CI check.)

## Anti-patterns

**Paving the cow paths.** Wrapping AI around a process that is already broken, so the brokenness now runs faster and wider. The control is the current-state map and the explicit per-step redesign decision before any tool is chosen.

**AI for its own sake.** Starting from "we should use AI" and reverse-engineering a problem to justify it. The tell is an opportunity statement written after the model was picked. The control is the order of operations: problem, then process, then data, then model. If the four-part statement cannot be written without naming a tool, there is no opportunity yet.

**Ignoring decision readiness.** Building a system whose output nobody is positioned or permitted to act on. The control is naming the human consumer and confirming their authority during scoping, not discovering at go-live that the recommendation has nowhere to go.
