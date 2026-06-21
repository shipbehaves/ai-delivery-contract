# Release-strategy selector

Choosing how to put an AI system in front of users is a safety decision, not a logistics detail. This template gives you a way to make that decision deliberately: first by separating three things teams routinely conflate, then by scoring eight named strategies on the dimensions that actually matter for a non-deterministic system, and finally by reducing the whole thing to a short decision guide you can apply in minutes.

This sits inside the Run & Sustain band of [`../THE-CONTRACT.md`](../THE-CONTRACT.md). The governance spine still applies: the system is in the register, the rollout strategy and the rollback plan are evidence, and one named owner signs the go-live.

## Three words that are not the same thing

Most "deployment" arguments are really three arguments wearing one name. Pull them apart before you choose anything.

- **Deploy: is the code running?** The new version is installed and reachable in the target environment. Nobody outside the team need see any change. Deploy is a technical event.
- **Release: can users see it?** The new behaviour is exposed to real users. This is the moment risk becomes real, because now a bad output reaches a person. Feature flags exist precisely to decouple this from deploy: you can have running code that no user can reach yet, and flip it on (or off) without another deploy.
- **Rollout: to whom, and how fast?** Given that you are releasing, which users get it first, in what order, and at what pace. This is the question the rest of this template answers.

The single most useful move is to decouple deploy from release with a flag, so that turning a system on and turning it off are both fast, reversible, and owned. Once that decoupling exists, the rollout question becomes tractable, because every strategy below is a different answer to "to whom, how fast, and how do I take it back."

## Why AI changes the calculus

For deterministic software, a passing test suite is strong evidence that the deployed code behaves as the tested code did. For an AI system, the behaviour you validated offline (against a golden dataset, at a pre-registered bar; see the eval gate in [`../docs/bands/build.md`](../docs/bands/build.md)) is necessary but not sufficient. Production data drifts from your test distribution, users phrase things you did not anticipate, and the same input can produce different outputs. The offline gate tells you the system is fit to be exposed; it does not tell you how it behaves once exposed.

That gap is why rollout strategy matters more for AI than for ordinary software. The strategy is how you learn the production behaviour with the blast radius held small, before it is large. Two dimensions carry most of that weight:

- **Blast radius:** if this version is wrong, how many users, and which ones, are harmed before you notice?
- **Rollback ease:** once you do notice, how fast and how cleanly can you take it back, and have you rehearsed it?

A strategy that keeps both small is a safe strategy. A strategy that makes either one large is a bet.

## The eight strategies, scored

| Strategy | First audience | Blast radius | Rollback ease | Fit for AI | When to use |
|---|---|---|---|---|---|
| **Big bang** | Everyone, at once | Maximum: every user hits the new version simultaneously | Hard: there is no smaller cohort to fall back to, only "off for everyone" | Anti-pattern. You learn the production behaviour from the entire user base at once, which is the opposite of holding the blast radius small | Only when the system is genuinely low-risk and small, or when a hard cutover is forced (a vendor shutdown, a regulatory date). Author and rehearse the rollback first |
| **Pilot** | A small, named group of real users who know they are first | Small and bounded: one team, one site, one segment | Good: a small, identified cohort is easy to revert and easy to debrief | Strong. A pilot gives you real users, real inputs, and a human feedback loop on output quality before scale, which is exactly what AI needs | When you need qualitative signal on whether the output is trusted and acted on, not just whether the system stays up. Pair with the adoption measures in Run & Sustain |
| **Phased waves** | Wave 1 (smallest, lowest-risk segment), then wider waves on a schedule | Grows wave by wave, never the whole population at once | Good: pause or revert the next wave; already-released waves are a known size | Strong. The default scaling path after a clean pilot. Each wave is a gate: metrics hold, or the next wave does not open | When a system has cleared pilot and you are scaling to the full population deliberately. This is where most AI rollouts should spend their time |
| **Canary** | A small percentage of live traffic, usually chosen automatically | Small and capped by the percentage you set (for example 1%, then 5%) | Good, and often automatic: a metric breach can route traffic back with no human in the path | Strong, with one caveat: canary watches metrics, so it only catches what your metrics catch. For AI, add model-behaviour signals (grounding, refusal rate, drift), not just system health | When you have automated, trustworthy production signals and want progressive exposure driven by them. Strongest in combination with shadow before it and phased after it |
| **Ring** | Concentric rings of users, innermost first (the team, then early adopters, then everyone) | Grows ring by ring; the inner rings are the people most able to absorb a fault | Good: promote or hold at any ring boundary | Strong, and well-suited to AI because the innermost ring can be the people who understand the system's limits and will report odd output rather than act on it | When your population has natural tolerance tiers and you want the most resilient users to absorb early faults. A structured cousin of phased waves |
| **Shadow** | Nobody: the system runs on real production inputs but its output is logged, not served | None on users: outputs are never shown or acted on, so a wrong answer harms no one | Trivial: there is nothing to roll back, because nothing was released | Strongest first step for AI. You see how the system behaves on real, live inputs with zero user risk, and you can compare its output against the current path or against later human decisions | Always available as the opening move for a higher-risk AI system. Run it long enough to see the production input distribution, then graduate to canary or pilot |
| **Blue-green** | Everyone, switched from the old environment ("blue") to the new ("green") in one cutover | Maximum at the moment of switch: it is an instant, full-population release | Excellent for the rollback action itself: flip traffic back to blue. But it reverts everyone at once, the same blast radius in reverse | Technical-only. Blue-green solves "how do I cut over and back cleanly", not "how do I expose new behaviour to a few users first". It is an infrastructure pattern, not a safe-exposure strategy | As the deployment substrate underneath a safer rollout, never as the rollout strategy itself. Use it to make cutover and rollback fast, then layer canary or phased on top to control exposure |
| **A/B** | Two (or more) cohorts, each served a different version, compared on an outcome metric | Bounded by the test cohort sizes, but every cohort is a real release to real users | An experiment, not a safety mechanism. It answers "which version performs better", not "is this version safe to expose". Both arms are live to users | When you have a falsifiable hypothesis about an outcome and enough traffic for a valid comparison. Treat it as measurement layered on top of a safe rollout, never as the thing that keeps you safe |

## The opinionated path

The strategies are not equals, and treating them as a neutral menu is the mistake. For a non-deterministic AI system the order is:

- **Shadow first.** Learn the production behaviour at zero user risk. Nothing is served, so nothing can harm.
- **Then canary or pilot.** Expose a small, capped, watched slice. Canary when you trust automated production signals; pilot when you need a human read on whether the output is trusted and acted on.
- **Then phased waves (or rings).** Scale deliberately, each wave a gate, the blast radius never the whole population at once.

The named exceptions:

- **Big bang is the anti-pattern.** Switching everyone at once with no shadow, no canary, and no rehearsed rollback is the failure mode the contract names by name. The control is a staged rollout and a rollback plan authored and tested before launch.
- **Blue-green is technical-only.** It is how you cut over and revert cleanly, not how you decide who sees the new behaviour first. Use it under a safe rollout, never as one.
- **A/B is an experiment, not a safety strategy.** It tells you which version is better on a metric. It does not keep a bad version away from users, because both arms are live. Run it on top of a safe rollout when you have a real hypothesis, not instead of one.

Whichever path you pick, the rollback plan is not optional and not retrofitted. Before go-live, write it down with four fields, and treat anything missing as a blocker: the **trigger** (the specific condition that fires it, including model-behaviour thresholds, not only uptime), the **action** (the exact steps, ideally a flag flip), the **owner** (one named person, with the standing and the access to pull it), and **tested** (you have actually rehearsed the revert, not just documented it). A rollback plan that has never been run is a hope, not a control.

This holds across jurisdictions: a public risk-management process expects you to manage deployment risk and keep a way to stop the system, and a regional AI law may require a person who can halt a high-risk system. A staged rollout with a tested, owned rollback is how you satisfy both in practice rather than on paper. The specific legal mapping plugs into the jurisdiction slot; the staged-rollout-plus-rollback discipline does not change when the region does.

## Decision guide

1. **Start in shadow** whenever the system is higher-risk or you cannot yet predict its production behaviour: real inputs, no served output, zero user risk.
2. **Graduate to a small, capped slice:** canary if you trust automated production signals (including model-behaviour signals, not just system health), pilot if you need a human read on whether the output is trusted and acted on.
3. **Scale through phased waves or rings,** each step a gate that the previous step's metrics must clear; never expose the whole population at once.
4. **Refuse big bang** unless the system is genuinely low-risk or a hard cutover is forced, treat blue-green as the substrate and not the strategy, and run A/B only as an experiment on top of a safe rollout, with a tested, owned rollback authored before any of it goes live.
