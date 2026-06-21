# The risk register

A reusable AI risk register, with the authoring discipline that makes it worth keeping. This is the artifact named in the **Build** band of [`THE-CONTRACT.md`](../THE-CONTRACT.md): risk is a first-class workstream, not a status field. It also serves the governance spine, because the register and the AI register cross-reference each other (one system in the inventory, its open risks here).

The thesis it serves: governance is a thread, not a gate. A risk register is where that thread is either tended week by week or quietly abandoned. A register that nobody re-scores is documentation of past good intentions, not a control.

## How to write a risk that holds up

Five rules. Each one closes a way the artifact usually rots.

1. **Phrase every risk as cause, event, impact.** Use the grammar *if [cause], then [event], resulting in [impact]*. A line that reads only "prompt injection" is a topic, not a risk: it names no trigger and no consequence, so it cannot be scored or owned. The grammar forces all three. This is the same falsifiability the spec demands of acceptance criteria.

2. **Score likelihood times impact on a 5x5 scale.** Two anchored axes, one to five each, multiplied to a score from one to twenty-five. The severity key below fixes the bands so two people scoring the same risk land in the same place. Scoring is not the point; it is how you sort a long list and decide what gets attention first.

3. **One named owner per risk.** A named individual, never a team and never a role left blank. Two owners means zero: shared accountability is the absence of accountability. The owner is answerable for the response and for the re-score, and that answerability does not transfer to a vendor because the system uses a vendor's model.

4. **One of four responses, with a dated action.** Avoid (remove the cause), transfer (move the consequence to an insurer or a contract), mitigate (reduce likelihood or impact with a control), or accept (record the decision and who made it). "Monitor it" is not a response. Every response carries a specific action with a date, so the next review can ask whether it happened.

5. **Re-score the residual, and review on a cadence.** After the action lands, score the risk again: residual likelihood times residual impact, against a documented target. A residual that still sits above target is an open item, not a closed one. Review weekly for critical and high, monthly for medium, quarterly for low. **A risk unreviewed for a month is a governance failure, not a stale ticket.**

AI risk is not ordinary software risk. It degrades silently (a model can lose accuracy for weeks with no error and no alert), it behaves emergently, and it depends on data you may not control. The register is the discipline that surfaces those failures before an incident does.

## The register

| Risk ID | Statement (if / then / resulting in) | Category | Likelihood (1-5) | Impact (1-5) | Score | Owner | Response | Action (dated) | Residual | Last review |
|---|---|---|---|---|---|---|---|---|---|---|
| R-001 | If an attacker embeds instructions in retrieved content, then the model follows them over its system prompt, resulting in disclosure of data the user is not entitled to. | Security (OWASP LLM01: prompt injection) | 4 | 5 | 20 | A. Owner (platform) | Mitigate | Add a fail-closed input guard that strips and flags injected instructions, plus permission-aware retrieval that filters before rank; adversarial test set wired into the eval gate. Done by 2026-07-15. | 6 (L2 x I3) | 2026-06-18 |
| R-002 | If production input drifts from the golden dataset distribution, then accuracy falls without any error being raised, resulting in wrong outputs accepted as correct for weeks. | Model performance (silent drift) | 3 | 4 | 12 | B. Owner (ML) | Mitigate | Stand up sampled in-production evaluation against the golden set with a paged threshold and a documented retraining trigger. Done by 2026-08-01. | 4 (L2 x I2) | 2026-06-20 |
| R-003 | If the model produces a different qualified-rate across a protected group, then the system makes group-based decisions that breach fairness obligations, resulting in legal exposure and withdrawal of the system. | Fairness / compliance | 2 | 5 | 10 | C. Owner (product) | Avoid | Pre-register a four-fifths-rule fairness threshold as a hard gate in CI so a change that introduces disparity cannot merge; record the gate as evidence. Done by 2026-07-10. | 3 (L1 x I3) | 2026-06-19 |

Use neutral placeholder owners and dates as above; replace them with real names and real target dates in your own copy. The OWASP attribution names the public catalogue, not any product. Map every AI-specific security risk you carry (the rest of the OWASP Top 10 for LLM applications, and the agent-specific risks) to a named control the same way R-001 does: a threat with no control is an open risk, not a closed line.

### Category suggestions

A short, neutral taxonomy keeps the register sortable: security (prompt injection, data leakage, poisoning), model performance (drift, hallucination), fairness, data quality, regulatory or compliance, availability and cost, and vendor or model deprecation. Adapt to your context; keep the list short enough that every risk has an obvious home.

## The 5x5 severity key

Score likelihood across the top, impact down the side, multiply, and read the band. Anchor the scales in plain language before you score, so a "3" means the same thing to everyone.

**Likelihood (1-5):** 1 rare, 2 unlikely, 3 possible, 4 likely, 5 almost certain.
**Impact (1-5):** 1 negligible, 2 minor, 3 moderate, 4 major, 5 severe.

| Impact \ Likelihood | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **5 (severe)** | 5 | 10 | 15 | 20 | 25 |
| **4 (major)** | 4 | 8 | 12 | 16 | 20 |
| **3 (moderate)** | 3 | 6 | 9 | 12 | 15 |
| **2 (minor)** | 2 | 4 | 6 | 8 | 10 |
| **1 (negligible)** | 1 | 2 | 3 | 4 | 5 |

**Bands and the cadence they set:**

| Score | Band | Review cadence | Posture |
|---|---|---|---|
| 1-4 | Low | Quarterly | Accept or watch; record the decision. |
| 5-9 | Medium | Monthly | Treat with a dated action; re-score the residual. |
| 10-14 | High | Weekly | Active mitigation required; owner reports each review. |
| 15-25 | Critical | Weekly, escalate | Treat before the next gate, or record an approved exception with an owner, a rationale, and an expiry. |

The bands are not advisory. A critical or high residual that has not moved is the thing a periodic governance review exists to catch, and an unreviewed entry at any band breaks the once-a-month floor.

## What this builds on

The cause-event-impact grammar, the four responses, and the named-owner discipline are general risk-management practice, aligned with public risk frameworks: **NIST AI RMF** (Govern, Map, Measure, Manage) for the process, **ISO/IEC 23894** and **ISO/IEC 31000** for the management of risk, and **ISO/IEC 42001** for the surrounding management system. The security rows map to the **OWASP Top 10 for LLM Applications** and its agent-specific companion. The fairness gate uses the **four-fifths rule** as its threshold. This template is the author's synthesis of those public sources into one opinionated, drop-in artifact.

The runnable gate that enforces a pre-registered threshold (including the fairness threshold referenced in R-003) is documented separately: see [`docs/bands/build.md`](../docs/bands/build.md). The register names the risk and the response; the gate is where one of those responses becomes code that blocks a weakening change.
