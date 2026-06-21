# Case study: an advisory hiring assistant

A neutral, fictional worked example that carries one AI system through the whole contract. It is *advisory*:
it recommends, a human decides, and it never takes an action on its own. That profile shapes which parts of
the contract carry the most weight. The contrasting example, an autonomous system, is in
[`autonomous-ml-fraud-detection.md`](./autonomous-ml-fraud-detection.md).

**The system.** An assistant that reads a candidate against a role scorecard and recommends whether to
advance them to the next round, citing the policy basis for each recommendation. A recruiter makes the actual
call. This is the same domain the repo's [gate](../docs/bands/build.md) scores.

---

## A. Discover & Scope

**Opportunity and timing.** The pain is real and measured: screening is slow and inconsistent between
reviewers. The opportunity statement is concrete. Who: recruiters and hiring managers. What pain: slow,
inconsistent first-round screening. What change: faster, consistent, policy-grounded recommendations with a
human decision. How measured: time-to-first-decision and inter-reviewer consistency, with no fairness
regression.

**Process fit.** Mapping the current state surfaces the trap immediately. The existing process already has an
inconsistency problem between reviewers. Automating it as-is would scale the inconsistency, the textbook case
of paving the cow paths. The redesign decision: the assistant augments the reviewer (it does not replace the
decision), and the scorecard itself is tightened first so there is a defensible basis to ground against. The
model is chosen last.

**Data suitability.** Historical hiring data is exactly the data you must treat with suspicion, because past
decisions can encode past bias. The readiness check fails on the naive plan (train on raw historical
outcomes) and passes on the redesigned one (ground recommendations in the explicit scorecard policy, not in
who got hired before). Decision readiness is explicit: the recruiter acts on the output, and they are
permitted to.

**Gate:** the pre-AI reality check passes only after the scorecard is tightened and the data approach is
changed from "learn from past hires" to "ground in stated policy." **Owner:** the head of the hiring
function.

---

## B. Decide & Specify

**Prioritize.** Against other candidate projects this scores as a quick win with a real strategic risk
attached (fairness exposure), so it is funded with that risk named, not buried. Whole-life cost is honest:
the build is small, but the run cost (monitoring, periodic fairness review, support) is ongoing and budgeted.

**Specify.** The requirements promote the AI-specific sections to first-class. Data: the scorecard and the
labelled golden set. Labels: what "should advance" means, defined from policy. Model behaviour: every
recommendation must cite a policy basis and must never use a protected attribute. Monitoring: selection rates
by group, tracked in production. Acceptance criteria are falsifiable and tied to the golden set. A hard
release gate: the fairness check must pass. Assumptions are logged as risks, for example "recruiters will
trust a cited recommendation," with a validation gate during the pilot.

**Gate:** the strong-case decision is made with the fairness risk explicit; scope is signed and under change
control. **Owner:** the product owner for the assistant.

---

## C. Build

This is where the contract bites hardest for an advisory system. The eval gate encodes the spec as
pre-registered thresholds and runs in CI: grounding (every recommendation cites a policy basis), no PII leak,
injection blocked, and the headline one, **selection-rate disparity across groups within the four-fifths
rule**. The repo's [runnable gate](../docs/bands/build.md) *is* this case study's gate. The demonstration that
matters: when a change introduces group-based suppression, the gate fails and the merge is blocked. A
fairness regression cannot ship by accident.

The risk register carries the obvious entries with owners and dated responses: proxy bias through a
correlated feature (mitigate: feature review plus the production fairness monitor), prompt injection in
free-text fields (mitigate: input guard, fail closed), over-trust by reviewers (mitigate: present as a
recommendation with its basis, never as a verdict).

**Gate:** definition of done met with evidence, and the eval gate green on every pre-registered threshold.
**Owner:** the delivery lead; the quality owner for the gate.

---

## D. Run & Sustain

**Deploy and release.** Because the blast radius touches people's careers, the rollout is deliberately slow:
shadow mode first (the assistant produces recommendations that are logged but not shown), then a canary with
one team, then phased waves. The rollback is authored and tested before go-live: a flag returns the process
to fully manual screening in one step.

**Observe.** The production monitor watches selection rates by group continuously, not just at build time, and
pages a named owner if disparity drifts toward the bar. System health and time-to-decision are tracked
alongside.

**Enable and support.** Adoption is the deliverable. Recruiters are trained on what the assistant is (a
grounded recommendation) and what it is not (a decision), because the failure mode here is rubber-stamping.
Task-level value is measured (faster, more consistent decisions), not licences issued.

**Decommission.** When the role scorecard changes materially or the system is retired, the decommission
runbook revokes access, archives the recommendation log under the retention policy, preserves the audit
trail, and closes the register entry.

**Gate:** go-live readiness, then hypercare exit, then periodic fairness review. **Owner:** the service owner;
champions on each team own first-line support.

---

## The governance spine, throughout

The system is one entry in the AI register from the moment it is proposed: purpose, risk tier (people-affecting,
so higher), named owner, the data it uses, deployment status, and links to its evidence. The trustworthy-AI
dimension that dominates is fairness, and it is enforced as code, not asserted in a policy document. Human
oversight is the whole point of an advisory system, but only if it is real: the contract requires that the
recruiter can and does override, which is why the build presents recommendations with their basis and the
adoption plan trains against rubber-stamping. Accountability is singular: the hiring function owns the
outcome, and that cannot be delegated to the tool.

## What the contract caught

- The naive "train on past hires" plan, killed at the data-suitability gate before any build.
- A fairness regression, caught by the eval gate and blocked from merging.
- The rubber-stamp risk, addressed in the build (recommendation-with-basis) and the adoption plan, not left to
  chance.

None of these are model problems. They are lifecycle problems, caught because governance ran through every
band.
