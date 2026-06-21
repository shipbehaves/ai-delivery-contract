# Data suitability and quality checklist

A reusable assessment for the first delivery band, [Discover & Scope](../docs/bands/discover-scope.md). Use it before any budget is committed and before any model is chosen. It answers one question with evidence: is the data fit to carry the weight this system will put on it?

The thesis behind this file: most failures attributed to models are really failures of data, asked about too late. A capable model on top of unfit data produces confident nonsense. So the data assessment is a gate, not a formality, and it has two thresholds, not one: a lower bar to start building, and a higher bar to run in production. Clearing the first does not clear the second.

This is a synthesis built on public sources. The readiness ladder generalises the idea of staged data maturity (Lawrence, "Data Readiness Levels", arXiv:1705.02245). The six quality dimensions are the long-established data-management dimensions in common public use. The governance criteria map to the public instruments named in [`FRAMEWORKS.md`](../FRAMEWORKS.md): NIST AI RMF, ISO/IEC 42001 and 23894, the EU AI Act, and GDPR for de-identification and lawful basis.

How to use it: walk the ladder to place the dataset on a rung, then run the six-dimension checklist as the quality cross-check, then confirm the three readinesses. The output is a short, dated, owned assessment that the band gate can act on.

---

## Part 1: the readiness ladder

Score the dataset against the rungs below, lowest first. A dataset sits at the highest rung whose requirements it fully meets, not the highest rung it touches. Each rung names what must be true and what evidence proves it.

The rule of two thresholds:

- **The build threshold (rung 5).** The minimum to start building or training. Below this, you are not blocked by the model, you are blocked by the data, and building first wastes the budget.
- **The production threshold (rung 6).** The minimum to run the system live for real decisions. The gap between rung 5 and rung 6 is governance: lineage, ownership, retention, and the controls that make the data trustworthy over time, not just usable once.

| Rung | Name | What it requires | How to evidence it |
|---|---|---|---|
| 1 | Identified | The data the system needs has been named and located. It may not be captured yet. | A source inventory: each source named, with description and known gaps. |
| 2 | Captured | The data exists and is retained somewhere, but is not yet usable (locked in documents, logs, or systems you cannot query). | A pointer to the store, and an honest note on why it is not yet usable. |
| 3 | Structured | The data is queryable but dirty: missing values, duplicates, inconsistent formats. | A profiling run showing record counts, null rates, and obvious defects. |
| 4 | Clean and accessible | The data is queryable, reasonably clean, and a team can get to it under a known access path. | A passing data-validation run, plus the documented access path and permissions. |
| 5 | Build-ready | Features and labels exist (or can be derived), with enough volume and coverage to train or build against. Basic lineage is known. **This is the build threshold.** | A held-out sample, label definitions, a coverage check across the cases that matter, and a first lineage note. |
| 6 | Production-grade | Build-ready, plus governed: owned, with full lineage, a retention and deletion policy, a lawful basis, de-identification where required, and monitoring for drift over time. **This is the production threshold.** | A register entry with a named data owner, lineage to source, the retention policy, the de-identification record, and the monitoring plan with a paged owner. |

Reading the ladder against the gate:

- Below rung 4: a feasibility and cost risk. The work to reach build-ready may exceed the value of the use case. Decide that explicitly before proceeding.
- Rung 5: you may start the build. You may not go live.
- Rung 6: you may run in production, and the controls that keep the data trustworthy are in place and owned.

> **Anti-pattern: existence mistaken for readiness.** "We have the data" is rung 1 or 2, not rung 5. Internal data is not AI-ready data. The control is the ladder: name the rung, with evidence, before claiming the data is fit.

---

## Part 2: the six data-quality dimensions

The ladder says how ready the data is. The dimensions say how good it is. These are two axes, and quality is the second one: a dataset can sit high on the ladder and still fail on quality, so run this checklist as an independent cross-check, not a substitute for the ladder.

Score each source against each dimension. Any dimension that fails is a finding with an owner and a fix, not an average to be diluted by the others. A single failing dimension can sink an otherwise strong dataset.

- [ ] **Completeness.** Are the records and fields the system needs actually present, with acceptable missingness?
  - *Check:* null and missing-value rates per field, against a threshold set before you look.
  - *Evidence:* a profiling report showing per-field completeness and which fields are mandatory.

- [ ] **Accuracy.** Do the values reflect the real-world thing they describe?
  - *Check:* sample records against a trusted reference or ground truth and measure the error rate.
  - *Evidence:* a sampled accuracy audit with the reference named and the error rate recorded.

- [ ] **Consistency.** Do values agree with themselves across sources, records, and time (no contradictions)?
  - *Check:* cross-source and cross-field reconciliation for the same entity.
  - *Evidence:* a reconciliation report listing contradictions found and resolved.

- [ ] **Timeliness.** Is the data current enough for the decision it will feed, and refreshed often enough?
  - *Check:* the age distribution of records against the freshness the use case requires.
  - *Evidence:* the data's latency and refresh cadence, compared to the required freshness.

- [ ] **Uniqueness.** Is each real-world entity represented once, with duplicates resolved?
  - *Check:* duplicate-detection on the keys that identify an entity.
  - *Evidence:* a deduplication report with the duplicate rate before and after.

- [ ] **Conformity.** Do values follow the expected types, formats, ranges, and reference lists?
  - *Check:* schema and format validation against a documented expectation.
  - *Evidence:* a validation run citing the schema and the rule violations found.

> **Anti-pattern: the averaged score.** Rolling six dimensions into one number hides the dimension that fails. A dataset that is 95% on five dimensions and broken on accuracy is broken. Score per dimension; act on the lowest.

---

## Part 3: the three readinesses

Data readiness is necessary and not sufficient. Two more readinesses sit beside it, and the third is the one teams forget. All three must hold before the band gate passes.

- [ ] **Data readiness.** Is the data fit, and who owns it?
  - Cleared by Part 1 (the ladder) and Part 2 (the dimensions), with a named data owner. This is the bulk of the assessment above.

- [ ] **Process readiness.** Is the workflow the data feeds ready to receive AI, or does it need fixing first?
  - Good data poured into a broken process automates the breakage. The control is the current-state map and the per-step redesign decision in [Discover & Scope](../docs/bands/discover-scope.md), made before any tool is chosen. Do not pave the cow paths.

- [ ] **Decision readiness.** Who acts on the output, and are they allowed to?
  - This is the readiness most teams skip. A correct output that nobody is empowered to act on, or that lands with a person who lacks the authority or the standing to override it, produces no value. Name the human who is accountable for acting on the output, and confirm they can approve, override, or stop. Human oversight is a mechanism, not a sentiment.

> **Anti-pattern: the output with no owner.** A model that produces a recommendation no named person is allowed to act on. The control is decision readiness: name the accountable human, and confirm their authority, before the build, not after.

---

## The assessment output

The deliverable from this file is short and auditable, and it is what the band gate reads:

1. The source inventory and the rung each source sits on, with the evidence cited.
2. The six-dimension scores per source, with each failing dimension recorded as a finding with an owner and a fix.
3. The three readinesses confirmed, including the named data owner and the named accountable human for the decision.
4. A go or no-go against the threshold the use case needs: rung 5 to build, rung 6 to run.

Evidence or it didn't happen: every claim above is satisfied only when the document, the profiling run, or the signed approval exists, with a location and a date. An unmet item is an explicit risk with an owner and an expiry, not a silent gap.

This is the data half of one discipline that runs through the whole reference: set the bar before you look, then enforce it. The eval gate does it for model behaviour in the Build band ([see `docs/bands/build.md`](../docs/bands/build.md)). This checklist does it for the data that feeds it.
