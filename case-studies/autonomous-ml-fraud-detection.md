# Case study: an autonomous fraud-blocking system

A neutral, fictional worked example that carries a very different AI system through the same contract. This
one is *autonomous*: it takes an action (block a transaction) without a human in the loop on each decision,
because the volume and latency make per-decision review impossible. That single difference, from advise to
act, moves the weight of the contract to different bands. Compare with the advisory example in
[`advisory-genai-hr-assistant.md`](./advisory-genai-hr-assistant.md).

**The system.** A model that scores transactions in real time and automatically blocks those above a risk
threshold, holding them for review. Most decisions are never seen by a human before the action is taken.

---

## A. Discover & Scope

**Opportunity and timing.** The pain is measured in losses and in customer friction. The opportunity
statement: who, the fraud-operations team and customers; what pain, fraud losses and slow manual review; what
change, real-time automated blocking of high-risk transactions; how measured, fraud caught versus legitimate
transactions wrongly blocked (the false-positive cost is as real as the fraud).

**Process fit.** Unlike the advisory case, autonomy is justified here: the decision must be made in
milliseconds at high volume, so a human-on-every-decision design is not viable. The redesign decision is not
*whether* to automate but *where the human still sits*: on the threshold, on the sampled review, on the
appeals path, and on the kill switch. Augmentation moves from per-decision to by-design.

**Data suitability.** Transaction data is plentiful and labelled (chargebacks, confirmed fraud), so data
readiness is high, but two risks appear at this gate: labels lag reality (fraud is confirmed weeks later), and
fraud is adversarial (the distribution shifts as attackers adapt). Decision readiness is unusual: the
"decision-maker" for most cases is the system itself, which raises the bar on oversight design.

**Gate:** the pre-AI reality check passes, with autonomy explicitly justified and the human-oversight points
named up front. **Owner:** the head of fraud operations.

---

## B. Decide & Specify

**Prioritize.** High value, high risk. It is funded as a strategic bet, not a quick win, with the false-
positive cost modelled in the business case (a blocked legitimate customer is a real cost, sometimes a lost
one). Whole-life cost is dominated by run: continuous retraining against drift, monitoring, and an appeals
operation.

**Specify.** The AI-specific sections carry the load. Data: the labelled transaction history and the labelling
lag. Model behaviour: the action it may take (block and hold, never silently cancel) and the explicit ceiling
on autonomy. Monitoring: drift, false-positive rate overall and by customer segment, and block volume.
Acceptance criteria are falsifiable: detection rate above a bar, false-positive rate below a bar, and parity
of false-positive rate across segments within tolerance. A hard release gate covers all three. The most
important spec line is an oversight ceiling: if automated blocks exceed a set rate, the system degrades to
flag-for-human rather than block, automatically.

**Gate:** the strong-case decision, with the autonomy ceiling and the false-positive budget signed off.
**Owner:** the product owner, co-signed by risk.

---

## C. Build

The eval gate is pre-registered and CI-wired, as always, but the categories differ from the advisory case.
Here they are: detection rate, false-positive rate, **false-positive-rate parity across customer segments**
(the fairness metric for an autonomous blocker is "are we wrongly blocking one group more than another"),
and robustness to small adversarial perturbations of known fraud patterns. The same principle as the repo's
[runnable gate](../docs/bands/build.md) applies: a change that pushes any category past its bar cannot merge.

The risk register is heavier and the responses are sharper because the action is autonomous and close to
irreversible for the customer in the moment: adversarial drift (mitigate: drift monitor plus scheduled
retraining; accept residual), label lag poisoning retraining (mitigate: hold-out validation on confirmed
labels only), and the catastrophic case, a bad model version blocking a wave of legitimate customers
(mitigate: the autonomy ceiling plus a kill switch plus staged rollout).

**Gate:** definition of done with evidence, eval gate green on all categories. **Owner:** the delivery lead;
quality owner for the gate; risk co-owns the autonomy controls.

---

## D. Run & Sustain

This is where an autonomous system lives or dies, so the contract's weight sits here.

**Deploy and release.** Shadow mode is not optional: the model scores live traffic and its *would-have-blocked*
decisions are logged and compared against outcomes, with no customer impact, until the false-positive budget
is demonstrably met. Then canary on a small slice, then phased. The kill switch is a control-plane primitive:
one action reverts to the prior model or to flag-only, without a code deploy, and it is tested before go-live.

**Observe.** Three layers, but the model layer is the critical one: drift detection, false-positive rate
overall and by segment in production (not just at build), and block volume against the autonomy ceiling.
Sustained breach arms the kill switch automatically. Every metric pages a named owner.

**Enable and support.** The "users" are the fraud-operations reviewers handling held transactions and the
appeals path for wrongly blocked customers. Adoption here means a well-run appeals and review operation, not
seat licences. The support playbook covers the customer-facing failure (a legitimate transaction blocked) as a
first-class incident type.

**Decommission.** Retiring a model version is routine (it happens at every retrain), so rollback and version
pinning are everyday mechanics, not just end-of-life. Full decommission revokes access, archives decisions
and labels under retention, preserves the audit trail, and closes the register entry.

**Gate:** go-live readiness with the kill switch tested and the false-positive budget met in shadow; then
continuous monitoring with the autonomy ceiling enforced. **Owner:** the service owner; risk owns the kill-
switch policy.

---

## The governance spine, throughout

The register entry is high risk because the system takes consequential, near-irreversible action on
customers. Human oversight is real but redesigned for autonomy: not a human per decision, but a human on the
threshold, the sampled review, the appeals path, and the kill switch, with documented triggers for
intervention. The trustworthy-AI dimensions that dominate are safety (the autonomy ceiling and kill switch),
robustness (adversarial drift), and fairness (false-positive parity), with accountability singular: fraud
operations owns the outcomes, including the wrongly blocked customer, and that cannot be delegated to the
model.

## What the contract caught, and how the emphasis shifted

- Autonomy was *justified at the discovery gate*, not assumed, and the human-oversight points were named
  before any build.
- The fairness metric changed shape: for an autonomous blocker it is false-positive parity, not selection-
  rate parity. The contract is the same; the metric fits the system.
- The catastrophic failure (a bad version blocking legitimate customers at scale) is owned by three stacked
  controls, the autonomy ceiling, the kill switch, and staged rollout, all of which live in Run & Sustain.

The advisory system put its weight on Build (fairness in the eval gate) and adoption (anti-rubber-stamp). The
autonomous system puts its weight on Run & Sustain (oversight by design, kill switch, drift). Same contract,
different center of gravity, because value and harm are created at different stages for the two systems.
