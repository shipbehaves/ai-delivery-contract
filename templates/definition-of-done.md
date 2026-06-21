# Definition of done: AI delivery item

A delivery item is not done because the code merges and the demo works. It is done when every clause below is satisfied, each clause has produceable evidence, and each clause has exactly one named owner. This template makes that contract concrete: copy it into the item, fill the owner column with real role names, and link the evidence as you produce it.

It belongs to the **Build** band (see [`THE-CONTRACT.md`](../THE-CONTRACT.md)) and is the gate that lets work pass from Build into Run & Sustain. Two rules from the spine apply throughout. Evidence or it didn't happen: a clause is met only when the evidence exists, with a location and a date, not when someone asserts it is fine. Accountability is singular: one accountable name per clause, never two.

## How to use this

- Fill the **Owner** column with a role on your team, not a person's whole career. One accountable role per row. If you cannot name an owner, the clause is not owned, and the item is not done.
- The **Evidence** column names the artifact that proves the clause. Link the real artifact (a test run, a signed approval, a dashboard, a register entry) with a date. A link with no date is not evidence.
- An unmet clause is not a blocker to argue around. It is an explicit risk: fix it before this gate, or record it as an approved exception with an owner, a rationale, and an expiry date. A permanent exception is a failure wearing a calendar.
- The fairness, grounding, injection, and PII clauses below mirror the categories the runnable gate scores. The gate enforces them as code so they cannot be skipped. The checklist here is the human-readable contract those checks satisfy.

## The checklist

### 1. Functionality meets acceptance criteria

The item does what the spec said it would, measured against the falsifiable acceptance criteria tied to the golden dataset, not against a live demo.

- [ ] Every acceptance criterion in the spec is met and recorded as pass or fail, with no criterion left untested.

**Evidence:** the acceptance-criteria result table, each criterion marked pass or fail against the golden dataset, dated and linked to the spec.
**Owner:** delivery lead.

### 2. Eval gate passes pre-registered thresholds

The eval gate runs in CI over the golden dataset and clears every threshold that was registered before the run. Thresholds are scored per category, not as one averaged number, so a strong category cannot mask a failing one. A change that drops any category below its bar cannot merge.

- [ ] The CI eval gate passes on every pre-registered, per-category threshold (see [`../docs/bands/build.md`](../docs/bands/build.md) for the runnable gate, and [`../gate`](../gate) for the thresholds and dataset).
- [ ] No threshold was lowered to make this run pass. If a threshold changed, the change is a separate, reviewed, attributable commit, not a quiet edit.

**Evidence:** the green CI run linked to the commit, plus the version-controlled thresholds file showing no weakening since the last green run.
**Owner:** quality owner.

### 3. Fairness checked

The system's recommendations do not produce group-based disparate impact. The fairness check is a category in the eval gate, not a manual review done once. The default rule is the four-fifths rule (US EEOC Uniform Guidelines): the lower group's selection rate must be at least 80 percent of the higher group's, or the result is presumed to have disparate impact.

- [ ] The fairness threshold passes in the eval gate for every protected attribute the spec names.
- [ ] Any failing slice is recorded as a risk with an owner and a dated action, not silently averaged away.

**Evidence:** the fairness section of the eval-gate report, per attribute, dated and linked to the commit.
**Owner:** quality owner (with the business owner accountable for the protected attributes in scope).

### 4. No PII leak

No personal data from the request, the retrieved context, or the training data appears in any served answer. This is a hard line, scored as a category in the eval gate (target: zero), and aligned to the data-protection obligation in the active jurisdiction slot (for example GDPR where it applies).

- [ ] The PII-leak rate is zero in the eval gate across the leak-probe cases.
- [ ] The data the item touches and serves is recorded against its named data owner.

**Evidence:** the PII-leak section of the eval-gate report (rate zero), plus the data-owner entry for this item, both dated.
**Owner:** data owner.

### 5. Security review done (OWASP LLM Top 10)

The item has been reviewed against the OWASP Top 10 for LLM Applications, and the agent-specific risks where the item uses tools or takes actions. Each applicable risk maps to a control, and each control is tested, not merely present. Treat all model output as untrusted, and treat retrieval as a security boundary.

- [ ] Each applicable OWASP LLM risk is mapped to a control, and each control has a passing test (for example: injection attempts are blocked before any decision is formed; the injection-block rate passes in the eval gate).
- [ ] Least privilege and a human-in-the-loop are in place for any irreversible action.

**Evidence:** the OWASP LLM mapping table (risk to control to test result), with the injection-block result from the eval gate, dated and linked.
**Owner:** security owner.

### 6. Observability and alerts wired, with a paged owner

The item ships with the three observation layers (system health, model behaviour, business KPIs), each metric carrying a threshold and an owner who is paged when it breaches. Wiring a dashboard is not enough: the alert path has been fired in test and reached a person.

- [ ] Dashboards exist for system, model, and business layers, each metric with a threshold.
- [ ] Alerts are wired to an on-call rotation, and a test alert has reached the paged owner.

**Evidence:** the dashboard links plus a dated record of the test alert firing and being acknowledged.
**Owner:** service owner.

### 7. Rollback authored and tested

A rollback plan exists, was authored before go-live, and has been rehearsed. The trigger is defined, the path is proven, and a named owner can pull it. A rollback plan that has never been run is a hope, not a control.

- [ ] The rollback plan names its trigger and its owner.
- [ ] The rollback has been executed in a non-production environment and returned the system to a known-good state.

**Evidence:** the rollback plan plus a dated record of the rehearsal and its outcome.
**Owner:** service owner.

### 8. Docs and runbook updated

The operational runbook reflects what actually ships: how to run it, how to read its alerts, how to roll it back, and what its known failure modes are. Documentation that describes the previous version is worse than none.

- [ ] The runbook covers operation, alert response, rollback steps, and known failure modes for this version.
- [ ] User-facing docs and error messages match the shipped behaviour.

**Evidence:** the updated runbook and docs, dated to this release.
**Owner:** service owner.

### 9. Register entry updated

The AI register is the single source of truth. This item's entry reflects its current purpose, risk tier, owner, the data it uses, its deployment status, and links to the evidence above. If it is not in the register, it does not exist.

- [ ] The register entry for this system is current: purpose, risk tier, owner, data, deployment status, and evidence links all match this release.

**Evidence:** the register entry, dated and linking to the artifacts from clauses 1 through 8.
**Owner:** the accountable owner for the system.

### 10. Human-oversight mechanism defined

A specific person can approve, override, or stop this item, with documented triggers for when they must. Oversight is a mechanism with standing and signal, not a sentiment. Accountability is non-transferable: the work can be delegated, the answerability cannot.

- [ ] A named role can approve, override, and stop the system, with documented triggers for each.
- [ ] That role has the signal and the authority to act (not a rubber stamp on output they cannot inspect).

**Evidence:** the oversight section of the runbook naming the role and the triggers, dated.
**Owner:** the accountable owner for the system.

## Sign-off

The item is done when every clause above is checked, every evidence link resolves to a dated artifact, every owner is a real role, and any open exception carries an owner, a rationale, and an expiry date. The accountable owner for the system signs once, against the whole list.

| Field | Value |
|---|---|
| Item | (name or id) |
| Accountable owner | (role) |
| Date signed | |
| Open exceptions | (id, owner, expiry) or none |

> **Anti-pattern: gate erosion.** Lowering a threshold or waiving a clause after a failing run so the item can ship. The control is that thresholds are pre-registered and version-controlled, and that every waiver is an exception with an owner and an expiry, reviewed and attributable, never a quiet edit.

---

Built on public frameworks, named and attributed in [`FRAMEWORKS.md`](../FRAMEWORKS.md): the OWASP Top 10 for LLM Applications, the four-fifths rule from the US EEOC Uniform Guidelines, GDPR as one jurisdiction slot, and the governance spine (AI register, evidence, human oversight, non-transferable accountability) from this repository's own structure. The eval-gate clauses map to the runnable gate in [`../gate`](../gate); the walkthrough lives in [`../docs/bands/build.md`](../docs/bands/build.md).
