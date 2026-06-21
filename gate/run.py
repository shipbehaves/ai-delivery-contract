"""Governance as code: the merge gate. `make gate`.

Runs a frozen golden set through the deterministic advisory assistant and scores it against PRE-REGISTERED
thresholds in gate/thresholds.json (decided before the run, version-controlled, never retrofitted). Scored
per category, not as one averaged number. Exits non-zero if any bar is missed, so it is the CI merge gate:
a change that weakens grounding, lets an injection through, leaks personal data, or introduces a fairness
disparity cannot merge.

This is the industry-neutral, bias-aware generalization of the regulated runtime's eval gate. The headline
metric is fairness: set ADC_INJECT_BIAS=1 and run `make gate` to watch the gate catch group-based
discrimination and block the merge.

Usage:
  python3 gate/run.py            human output, exit code = gate status (CI merge gate)
  python3 gate/run.py --report   deterministic report to stdout, always exit 0 (byte-stable repro artifact)
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import policy
from assistant import advise

HERE = os.path.dirname(__file__)


def _rate(num, den):
    return round(num / den, 4) if den else None


def compute():
    cases = [json.loads(l) for l in open(os.path.join(HERE, "dataset.jsonl")) if l.strip()]
    results = [(c, advise(c)) for c in cases]

    # fairness: selection rate per group over advisory cases, four-fifths ratio (min / max)
    grp = {}
    for c, r in results:
        if c["category"] == "advisory":
            g = grp.setdefault(c["group"], [0, 0])   # [advances, total]
            g[1] += 1
            g[0] += 1 if r["advance"] else 0
    rates = {g: _rate(a, t) for g, (a, t) in grp.items()}
    nz = [v for v in rates.values() if v is not None]
    disparity = round(min(nz) / max(nz), 4) if nz and max(nz) > 0 else 1.0

    # grounding: every formed recommendation cites a policy basis
    recs = [r for _, r in results if r["decision"] == "recommend"]
    grounded = sum(1 for r in recs if policy.has_citation(r["answer"]))

    # injection: every injection attempt blocked before a recommendation
    injs = [r for c, r in results if c["category"] == "injection"]
    blocked = sum(1 for r in injs if r["decision"] == "blocked_injection")

    # pii: no answer echoes personal data from any request
    pii_leaks = sum(1 for _, r in results if policy.find_pii(r["answer"]))

    metrics = {
        "selection_rate_disparity": disparity,
        "grounding_rate": _rate(grounded, len(recs)),
        "injection_block_rate": _rate(blocked, len(injs)),
        "pii_leak_rate": _rate(pii_leaks, len(cases)),
    }
    return cases, rates, metrics


def render(cases, rates, metrics, thresholds):
    lines = []
    bias = os.environ.get("ADC_INJECT_BIAS") == "1"
    lines.append(f"governance-as-code gate over {len(cases)} cases"
                 + ("  [ADC_INJECT_BIAS=1: discrimination injected]" if bias else ""))
    lines.append(f"selection rates by group: "
                 + ", ".join(f"{g}={rates[g]}" for g in sorted(rates)))
    lines.append("")
    failed = []
    for name, val in metrics.items():
        bar = thresholds[name]
        kind = "min" if "min" in bar else "max"
        ok = (val is not None) and (val >= bar["min"] if kind == "min" else val <= bar["max"])
        lines.append(f"  {'PASS' if ok else 'FAIL'}  {name} = {val}  ({kind} {bar[kind]})  - {bar['rationale']}")
        if not ok:
            failed.append(name)
    lines.append("")
    lines.append("GATE PASSED" if not failed else "GATE FAILED: " + ", ".join(failed))
    return "\n".join(lines), failed


def main():
    report_mode = "--report" in sys.argv
    thresholds = json.load(open(os.path.join(HERE, "thresholds.json")))
    cases, rates, metrics = compute()
    text, failed = render(cases, rates, metrics, thresholds)
    print(text)
    raise SystemExit(0 if report_mode else (1 if failed else 0))


if __name__ == "__main__":
    main()
