# The governance and trustworthy-AI spine

This is the depth view of the spine drawn across the top of [`THE-CONTRACT.md`](../THE-CONTRACT.md). The
one-page contract states the claim: governance is not a band, it runs across all four, and it is mostly
operational, not paperwork. This chapter is how that claim is built. It names the public instruments the
spine stands on, then describes the operating mechanisms that plug into every band, so that a team can run
the spine rather than admire it.

The thesis the spine serves is the same one the whole reference serves. AI value is a lifecycle property, and
governance is the thread that holds the lifecycle together. A control that exists only at a final review is a
gate, and a gate at the end is theatre. The spine exists so that every band (Discover & Scope, Decide &
Specify, Build, Run & Sustain) carries its own evidence, its own owner, and its own ability to stop.

## The four public instruments, stacked

The spine does not invent its own governance theory. It stacks four public instruments that each answer a
different question, and it lets them compose. All four are named and attributed in
[`FRAMEWORKS.md`](../FRAMEWORKS.md).

1. **A values layer: the OECD AI Principles (2019, updated 2024).** This is the shared vocabulary for what
   trustworthy AI means: human-centred values, transparency, robustness, accountability. It answers *what do
   we owe*. It is not operational on its own, and it is not meant to be. It sets the direction the lower
   layers translate into mechanism.
2. **A risk-management process: the NIST AI Risk Management Framework (AI RMF 1.0, 2023).** Its four
   functions, Govern, Map, Measure, and Manage, give the spine its verbs. Govern sets the culture and the
   roles. Map establishes context and identifies risk. Measure analyses and tracks it. Manage acts on it and
   monitors the residual. This is the neutral core: it is industry- and region-independent, and it answers
   *how do we work the risk*.
3. **A management system: ISO/IEC 42001:2023.** Where NIST gives the risk verbs, ISO/IEC 42001 gives the
   operating rhythm: an AI management system run as plan-do-check-act, the same loop that ISO/IEC 27001 made
   ordinary for information security. It answers *how do we run this repeatably and provably at scale*. The
   plan-do-check-act cadence is what turns one-time diligence into a standing discipline.
4. **A legal-obligations layer in a swappable jurisdiction slot.** This is the only layer that is meant to be
   replaced. The worked example here is the EU AI Act (Reg. (EU) 2024/1689), with GDPR (Reg. (EU) 2016/679)
   as the privacy regime alongside it: risk tiers, provider and deployer roles, conformity obligations, data
   protection duties. Swap the region (a different national AI law, a different privacy regime, a sector rule)
   and the slot changes while the three layers above it do not. The neutral core stays put; the law plugs in.

Across all four, the dimensions a system must build in by design are the trustworthy-AI requirements from the
EU HLEG Ethics Guidelines for Trustworthy AI (2019): privacy, security, safety, fairness, robustness, and
accountability with transparency. These are not a separate workstream. They are the categories the eval gate
scores, the risks the register tracks, and the properties human oversight protects. Fairness, for instance,
is enforced as code in the Build band (see [`docs/bands/build.md`](./bands/build.md)), not asserted in a
policy document.

This is a stack, not a pyramid. The reference deliberately does not reproduce any organisation's proprietary
maturity model or its diagram. Instead of asking how mature a programme is on a fixed ladder, the spine asks
a sharper question of every system in every band: is there an entry, an owner, evidence, and a way to stop.

## Mechanism 1: the AI register is the single source of truth

The register is the spine made concrete. One entry per AI system, and every entry carries the same fields:
purpose, risk tier, a single named owner, the data it uses, its deployment status, and links to its evidence.
It is reviewed at least annually, and more often when the system or the law around it changes. The template
is [`../templates/ai-system-register.md`](../templates/ai-system-register.md).

The operating rule is blunt: if it is not in the register, it does not exist. A system absent from the
register is not low-risk, it is ungoverned, which is the highest risk there is, because nobody is watching
it. The register is what makes the rest of the spine addressable. Every gate in every band can ask one
question, "which register entry, and where is its evidence," and get a single answer.

## Mechanism 2: evidence-or-it-didn't-happen

A control is real only when you can produce its evidence: a document, a test result, a signed approval, each
with a location, an owner, and a date. A control described in a policy but unproduceable on request is not a
control, it is an intention.

This has a strict corollary. An unmet control is not a quiet gap to be tidied later. It is one of two things:
an explicit risk, fixed before the next gate, or an approved exception with a named owner, a written
rationale, and an expiry date. The expiry is the load-bearing part. An exception without an expiry is a
permanent hole that everyone has agreed to stop looking at. Evidence-or-it-didn't-happen is what lets an
audit reconstruct any decision, and it is what stops governance from degrading into a set of confident claims
nobody checked.

## Mechanism 3: provider versus deployer roles

Obligations attach to roles, not to good intentions, so the role has to be named. The EU AI Act draws the
line the spine uses as its general case: the *provider* develops or places the system on the market, and the
*deployer* puts it to use. They carry different duties. Most teams assume they are deployers, which feels like
the lighter role.

The trap is that a deployer can become a provider without meaning to. Rebrand a system under your own name,
or modify it substantially (change its intended purpose, retrain it on your data, alter its behaviour past
the point where the original provider's testing still holds), and the obligations of a provider can attach to
you. The register entry should record the role explicitly and re-check it whenever the system is modified.
Naming the role is cheap. Discovering at audit that you became a provider a year ago is not.

## Mechanism 4: human oversight as a real mechanism

Human oversight is a mechanism, not a sentiment. The test is whether a specific, named person can do three
things and has the standing to do them: approve, override, and stop. Each must have documented triggers, the
conditions under which the human must act rather than may. A stop with no trigger and no authority is a label
on an org chart.

Underneath oversight sits the rule the whole reference keeps returning to: accountability is singular and
non-transferable. One accountable name per system, per deliverable, per risk. You can outsource the work to a
vendor, a contractor, or a model. You can never outsource the answerability. When the system is asked who
decided this, there has to be one name, and that name has to have been able to say no.

## Anti-patterns

> **Governance as paperwork.** A binder of policies, an annual attestation, and no produceable evidence that
> any control runs day to day. The control is evidence-or-it-didn't-happen: a policy with no test result, no
> location, and no date governs nothing.

> **Rubber-stamp oversight.** A human-in-the-loop who approves everything because they have no time, no
> signal, and no authority to refuse. The control is a real override-and-stop mechanism, with documented
> triggers and the standing to use them.

> **Two means zero.** Naming two accountable owners for one system or risk, which guarantees neither owns it.
> Every entry in the register has exactly one accountable name.

> **Orphaned systems.** AI running in production that is not in the register, often a quiet pilot that became
> load-bearing without anyone tiering its risk or naming its owner. The control is the register itself and
> its one rule: if it is not in the register, it does not exist, so find it and enter it before it surprises
> you.
