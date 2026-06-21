# The AI delivery contract: from data to compliant production, in one voice

Most writing about putting AI into a business is split by discipline. The data scientists write about data.
The MLOps engineers write about pipelines. The governance people write about policy. The agile coaches write
about delivery. Each is fluent in one dialect and silent in the others. The person who actually has to ship
an AI system into a real organisation, and answer for it afterward, has to hold all of those dialects at once,
and there is almost nothing written at that altitude.

This is an attempt to write at that altitude. It is the prose form of a reference, with a companion repo that
draws the same thing as diagrams, templates, and one piece of runnable code. It names no employer and no
internal system. It is built generically, from the experience of taking AI into production responsibly, and
it is meant to be useful to anyone doing the same in any industry.

## The deployer's real question

A board member, a risk officer, and the engineer on call do not ask the same question, but underneath they
ask one thing: can we run this, get value from it, and still be able to explain what happened when someone
asks. "The model is good" is not an answer to that question. It is barely relevant to it. The model is the
most replaceable part of the whole system. What is hard, and what actually determines whether the thing
creates value or destroys it, is everything around the model: whether the problem was real, whether the data
was fit, whether the process was ready, whether the right people adopted it, whether you can prove it behaves,
and whether you can turn it off.

## The one opinion

**AI value is a lifecycle property, not a model property.** It is created or destroyed at every stage from
data to decommission, and governance is the thread that runs through all of those stages, not a gate bolted on
at the end. Once you accept that, the shape of the work changes. You stop asking "is the model good enough"
and start asking "is the lifecycle sound," because a brilliant model on top of unfit data, a broken process,
or no adoption plan produces nothing, and a modest model inside a sound lifecycle produces value for years.

The model, in this view, is one replaceable box in the middle. The product is the contract around it.

## An architecture is a contract between teams

Here is the working definition this reference is built on: an architecture diagram is a contract between teams
about what exists, what does not, and where responsibility lives. If your team cannot draw it on a whiteboard,
you have an opinion, not an architecture. That standard is demanding on purpose. It rules out the diagram that
is really a wish, the box with no owner, the arrow that no team has agreed to honour.

Drawn for the whole lifecycle, the contract has four bands, left to right, with a governance and
trustworthy-AI spine running across all of them.

The bands are **Discover & Scope**, **Decide & Specify**, **Build**, and **Run & Sustain**. The runtime
system, the request path of a single model call that most architecture writing treats as the whole subject,
is one part of the last band, not the whole picture. Each band names what must exist, the gate that lets work
pass to the next band, and the single accountable owner. The arrows between bands are not decoration. They are
gates, and work does not pass a gate until the named condition is met and the evidence exists.

## Walking the contract

**Discover & Scope** is the cheapest place to kill a bad AI idea and the most expensive place to skip. It
answers three questions in order, and refuses to let the model choice jump the queue. Is this worth doing, and
is now the time? Where does AI actually belong in the process, and what has to be fixed first? Is the data
fit, and who owns it? The reengineering lesson from the early nineties applies in full: do not automate a
broken process, because automating it makes it fail faster and at larger scale. AI amplifies the organisation
it lands in. It does not repair it. The model is chosen last, after the problem, the process, and the data
have each earned a yes. The gate is a plain reality check, and the owner is the business owner who will live
with the outcome, not the build team.

**Decide & Specify** chooses what to build first and specifies it precisely enough to build and to test.
Prioritisation runs two lenses and reconciles them, and treats *defer* and *eliminate* as first-class,
auditable outcomes rather than failures. The business case is whole-life, because build cost is a fraction of
run cost: you build once and run forever. The specification is where AI work departs from classic software.
The requirements promote data, labels, model behaviour, and monitoring to first-class sections, because those
are exactly the parts a normal software spec omits and exactly the parts that fail. Acceptance criteria are
falsifiable and tied to a golden dataset. Assumptions are logged as risks, each with an owner and a validation
gate, because an unvalidated assumption is just a risk with a deadline.

**Build** is delivery under uncertainty, and it is one of the two bands the reference treats in depth. AI work
is research-shaped, so the honest variable is scope, not the deadline, and the delivery process needs an
experiment lane that can return a verdict of *killed* with the evidence attached. The load-bearing mechanism
in this band is the eval gate: a golden dataset scored against pre-registered thresholds, decided before the
run and committed to version control, scored per category rather than as one averaged number that hides a
regression, and wired into continuous integration so a change that drops any category below its bar cannot
merge. Risk is carried here as a first-class workstream, in a living register where each risk has a single
named owner and a dated response, not as a slide that is updated before the steering meeting.

**Run & Sustain** is where an AI system lives or dies, and where the contract puts its most weight. It
contains the runtime system, and it contains the things that runtime-only writing forgets. Deployment is two
problems, not one: the technical integration and the human one. The safe rollout path is shadow, then canary
or pilot, then phased waves, with the rollback authored and tested before go-live, because the big-bang
cutover is the anti-pattern that turns a model bug into an outage. Observability runs in three layers: system
health, model behaviour including drift and fairness in production, and business outcomes, each metric with a
threshold and an owner who is paged. Adoption is the deliverable, not go-live, so change management is
budgeted up front and measured honestly, in task-level value and real use, not licences sold or a satisfaction
smile sheet. And the band closes the loop most references leave open: decommissioning is a governed stage, with
access revoked, data handled under retention, the audit trail preserved, and the register entry closed.

## Governance is a thread, not a gate

The spine runs across all four bands because governance that is bolted on at the end is theatre. It is mostly
operational, not paperwork. It stacks four public instruments, a values layer, a risk-management process, a
management system, and a legal-obligations layer in a swappable jurisdiction slot, so that swapping the region
changes the mapping, not the architecture. On top of that stack it carries a few mechanisms that every band
plugs into. The AI register is the single source of truth: one entry per system, with a risk tier, a named
owner, and links to its evidence, and the rule that if it is not in the register, it does not exist. The
operating discipline is evidence-or-it-didn't-happen: a control is satisfied only when you can produce the
evidence, with a location and a date, and an unmet control is an explicit risk with an owner and an expiry,
not a silent gap. Human oversight is a real mechanism, a specific person who can approve, override, or stop,
with documented triggers, not a reassuring sentence in a policy. And accountability is singular and
non-transferable: one accountable name per system, per deliverable, per risk, because two names means nobody
owns it, and you can outsource the work but never the answerability.

## Governance as code, including fairness

Most governance is a document nobody enforces. The single most differentiated idea in this reference is that
governance can be enforced the way code is enforced, and the companion repo ships a small, dependency-free
proof of it. The worked domain is neutral: an assistant that recommends whether to advance a job candidate,
grounded in cited policy, with a human making the actual call. A golden dataset is scored against
pre-registered thresholds, and the headline threshold is fairness, measured as the selection-rate disparity
between groups against the long-standing four-fifths rule. The gate runs in continuous integration. When a
change introduces group-based discrimination, the gate fails, and the merge is blocked.

That is the whole argument in one command. The discrimination is real, the bar was set in advance, and the
gate enforces it the way a failing unit test blocks a bad commit. It is the difference between a fairness
policy in a binder and a fairness check that a careless refactor physically cannot get past.

## Same contract, different centre of gravity

The contract is one shape, but it does not weigh every band equally for every system, and that is a feature.
The companion repo carries two worked examples that make the point. The advisory hiring assistant above is
*advisory*: it recommends, a human decides, it takes no action on its own. For that system the contract's
weight lands on Build, where fairness is enforced in the eval gate, and on adoption, where the real risk is a
reviewer who rubber-stamps the recommendation instead of judging it. An autonomous fraud-blocking system is a
different animal: it acts in milliseconds, at volume, without a human in the loop on each decision. The same
contract applies, but its weight moves to Run & Sustain, where oversight is redesigned for autonomy (a human
on the threshold, the sampled review, the appeals path, and the kill switch, rather than on each decision),
and even the fairness metric changes shape, from selection-rate parity to false-positive parity, because the
harm is now wrongly blocking a legitimate customer. One contract, two centres of gravity, because value and
harm are created at different stages for the two systems.

## The failure modes are the point

A reference earns trust by naming what goes wrong and which control owns it. Building on a broken process is
owned by the current-state map made before any tool is chosen. A demo that never scales is owned by the
whole-life business case. A change that quietly weakens the system, including one that introduces bias, is
owned by the pre-registered eval gate in continuous integration. Prompt injection is owned by the input guard
that fails closed. An entitlement leak through retrieval is owned by permission-aware filtering. A failed
go-live with no way back is owned by the staged rollout and the rehearsed rollback. Stalled adoption and
hidden labour are owned by task-level value measurement. An unprovable history is owned by the
tamper-evident audit trail. And the failure underneath all of them, nobody is accountable, is owned by the
rule of one named owner per system, deliverable, and risk. None of these are model problems. They are
lifecycle problems, caught because governance runs through every band.

## What this is not, and how to run it

This is not a platform, not a product, and not anyone's internal system. It is a reference design plus one
runnable gate, built on public frameworks that are named and attributed, and synthesised into a single
opinionated contract. The contribution is the conjunction: the whole lifecycle held in one voice, the runtime
drawn as one band rather than the whole story, governance as the through-line rather than the afterword, and
one idea made concrete enough to run.

The companion repo runs the gate in seconds, with no model and no network, and shows it both passing and
failing on an injected fairness regression. The four-band contract, the C4 container diagram, the failure-mode
catalogue, the per-band depth, the reusable templates, and the two worked case studies are all there. The
model is one configurable box. The contract around it is the work.
