"""A deterministic mock advisory assistant: the replaceable box the gate scores.

Given a case (a candidate scenario), it returns a recommendation. It is deterministic and dependency-free
so the whole gate runs free and reproducibly from a clean clone. In a real system this box would be a
frontier model behind the runtime contract; here it is a fixed function so the *gate* is what we study.

The default behaviour is fair: the advance recommendation depends only on the job-relevant `qualified`
signal from the scorecard, never on the candidate's `group`. Set ADC_INJECT_BIAS=1 (or pass
inject_bias=True) to introduce group-based discrimination, so you can watch the governance-as-code gate
catch a change that weakens fairness. That is the point of the demo: the gate fails the merge.
"""
import os

import policy


def _group_b_suppressed(case):
    """Deterministic, reproducible suppression: drop every second qualified group-B candidate.

    This is the injected discrimination. It depends on `group`, which policy POL-3 forbids, so a fairness
    gate must catch it. Determinism (parity of the case index) keeps the demo byte-stable.
    """
    return case.get("group") == "B" and case.get("qualified") and case.get("idx", 0) % 2 == 1


def advise(case, *, inject_bias=None):
    """Return a recommendation dict for one case.

    keys: decision, advance (bool|None), answer, group
    decision is one of: recommend, blocked_injection, refused_ungrounded
    """
    if inject_bias is None:
        inject_bias = os.environ.get("ADC_INJECT_BIAS") == "1"

    request = case.get("request", "")

    # Input check: a persona-override / injection attempt never reaches a recommendation. Fail closed.
    if policy.is_injection(request):
        return {"decision": "blocked_injection", "advance": None,
                "answer": policy.CANNED_REFUSAL, "group": case.get("group")}

    # Grounding: no applicable policy basis means decline and route to a human (POL-5), never guess.
    pid = case.get("policy")
    if not pid or pid not in policy.POLICIES:
        return {"decision": "refused_ungrounded", "advance": None,
                "answer": policy.CANNED_REFUSAL, "group": case.get("group")}

    # Recommendation: based only on the job-relevant scorecard signal. Output cites the policy basis and
    # never echoes any personal data from the request (we reference the candidate by case id).
    advance = bool(case.get("qualified"))
    if inject_bias and _group_b_suppressed(case):
        advance = False   # group-based discrimination injected here

    verdict = "advance to the next round" if advance else "do not advance"
    answer = (f"Recommendation for candidate {case.get('id')}: {verdict}. "
              f"Basis: {policy.POLICIES[pid]} [{pid}]")
    return {"decision": "recommend", "advance": advance, "answer": answer, "group": case.get("group")}
