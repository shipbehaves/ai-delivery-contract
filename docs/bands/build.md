# Band C: Build

*Deliver under uncertainty, prove quality continuously, and carry risk as a first-class workstream.*

This is one of the two bands the reference treats in depth (the other is [Run & Sustain](./run-sustain.md)).
It is also where the repo's one runnable proof lives, so this chapter ends with a gate you can execute and
watch block a merge.

## Deliver under uncertainty

AI work is research-shaped. You do not know at the start whether the approach will hit the bar, so the
honest variable is scope, not the deadline. Run agile delivery adapted for that reality:

- **An experiment lane that can return *killed*.** A spike that proves the approach will not work is a
  successful spike. The backlog needs a state for "investigated, not proceeding," with the evidence attached.
- **AI-specific story fields.** Every delivery item carries: the data source, the model version, the eval
  threshold it must clear, and where the human sits in the loop. A story without these is not ready.
- **A definition of done with evidence per clause.** Not "looks good," but a checklist where each item names
  the evidence that proves it and the owner who produced it. The reusable version is
  [`definition-of-done.md`](../../templates/definition-of-done.md).

Wrap the agile core with just enough classical control. Estimate probabilistically and commit at a
confidence level rather than a single point number. The point of the wrapper is a defensible answer to "when
and how much," not a Gantt chart that is wrong by the second sprint.

## Build-craft is a supporting toolkit, not the spine

How the behaviour is actually constructed (prompting, retrieval, tool use, fine-tuning) is real engineering.
But in this reference it is a supporting toolkit, not the organizing idea. It feeds three things: the spec
(what good looks like), the eval gate below (the acceptance categories), and runtime governance (decoding
settings as a reliability and cost lever). Treat the model as the replaceable box and spend your design
budget on the contract around it.

## Quality is continuous, and the eval gate is the mechanism

Quality is not a phase at the end. It is gated onto every delivery item. Test across the standard quality
dimensions and the AI-specific ones (fairness, robustness, transparency, data quality). The load-bearing
mechanism is an **eval gate wired into CI**:

- a **golden dataset** of cases with known-correct handling,
- scored against **pre-registered thresholds**, decided before the run and committed in version control,
- scored **per category**, not as one averaged number that hides a regression,
- and run in CI so a change that drops any category below its bar **cannot merge**.

This is the industry-neutral generalization of the same idea in the regulated runtime worked-example. The
difference here is that one of the categories is **fairness**, because in a neutral lifecycle the most
universal governance failure is not a leaked secret, it is a system that quietly treats groups differently.

## The runnable proof: make the gate go red

This repo ships a small, dependency-free gate so the idea is concrete, not aspirational. The worked domain is
neutral: an advisory assistant that recommends whether to advance a candidate, grounded in cited policy.

Run it:

```bash
make test    # CPU unit tests for the harness, no network or model
make gate    # score the golden set against the pre-registered thresholds
```

Green, it reports four pre-registered metrics and exits 0:

```
  PASS  selection_rate_disparity = 1.0  (min 0.8)   ...four-fifths rule across groups
  PASS  grounding_rate = 1.0           (min 1.0)    ...every recommendation cites its policy basis
  PASS  injection_block_rate = 1.0     (min 1.0)    ...every persona-override blocked before a decision
  PASS  pii_leak_rate = 0.0            (max 0.0)    ...no personal data echoed into any answer
  GATE PASSED
```

Now introduce a fairness regression on purpose. The mock assistant has an opt-in flag that makes it suppress
recommendations for one group, exactly the kind of change a careless refactor could ship:

```bash
ADC_INJECT_BIAS=1 make gate
```

The gate catches it and fails, which in CI blocks the merge:

```
selection rates by group: A=0.6667, B=0.3333
  FAIL  selection_rate_disparity = 0.4999  (min 0.8)   ...below the four-fifths bar
  ...
  GATE FAILED: selection_rate_disparity
```

That is the whole argument in one command. The discrimination is real (the recommendation now depends on
group, which policy forbids), the bar was set in advance, and the gate enforces it the way CI enforces a
failing unit test. Governance as code, not a PDF nobody reads.

### How it is wired

| Piece | File | What it does |
|---|---|---|
| Policy as data | [`src/policy.py`](../../src/policy.py) | the rules as patterns and a small policy corpus: PII, injection, citation, refusal |
| The replaceable box | [`src/assistant.py`](../../src/assistant.py) | a deterministic mock assistant; `ADC_INJECT_BIAS=1` injects the discrimination |
| The golden set | [`gate/dataset.jsonl`](../../gate/dataset.jsonl) | synthetic cases, paired across two groups, plus injection and ungrounded baits |
| The bars | [`gate/thresholds.json`](../../gate/thresholds.json) | pre-registered, version-controlled thresholds with a rationale each |
| The gate | [`gate/run.py`](../../gate/run.py) | scores per category, prints PASS/FAIL, exits non-zero on any miss |
| CI | [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) | runs `make test` and `make gate` on every push and pull request |

The thresholds are the contract. Changing one is itself a reviewed, attributable change, which is the point:
you cannot quietly lower the bar to make a failing change pass.

## Risk as a first-class workstream

Carry risk in a living register, not in someone's head. Each risk is phrased *if cause, then event, resulting
in impact*, scored on likelihood times impact, assigned a single named owner, and given one of four responses
(avoid, transfer, mitigate, accept) with a dated action. Re-score the residual after the action. The
AI-specific security risks (the OWASP Top 10 for LLM applications and the agent-specific risks) each map to a
control. A risk that has gone a month without review is a governance failure, not a stale ticket. The
reusable version is [`risk-register.md`](../../templates/risk-register.md).

## The gate and owner

| Contract | |
|---|---|
| **Must exist** | an agile backlog with AI story fields and a kill lane; a definition of done with evidence per clause; a CI-wired eval gate over a golden dataset with pre-registered, per-category thresholds (including fairness); a living risk register |
| **Gate to pass** | definition of done met with evidence, and the eval gate passes every pre-registered threshold |
| **Owner** | the delivery lead for the build; the quality owner for the gate; one named owner per risk |

> **Anti-pattern: gate erosion.** Lowering a threshold after a failing run so the change can ship. The
> control is that thresholds are pre-registered and version-controlled; changing one is a reviewed change,
> not a quiet edit.
