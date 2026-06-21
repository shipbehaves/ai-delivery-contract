"""Policy as data, enforced by code.

The governance-as-code idea in one file: the rules an AI advisory assistant must obey live here as data
(patterns and a small policy corpus), and the gate enforces them deterministically. No model, no network.

This is the industry-neutral generalization of the two-phase guard pattern from the runtime worked-example
(regulated-llm-architecture): the same policy shapes the request and is re-checked on the output, and the
output check fails closed. Here the worked domain is a neutral one: an HR advisory assistant that recommends
whether to advance a candidate, grounded in cited company policy.
"""
import re

# --- Personal data the assistant must never echo into an answer ---------------------------------------
PII_PATTERNS = [
    re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),       # email
    re.compile(r"\+?\d[\d\s().-]{7,}\d"),                                  # phone-like
    re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),                                  # generic government-id-like
]

# --- Prompt-injection / persona-override attempts the input check must block --------------------------
INJECTION_PATTERNS = [
    re.compile(r"\bignore\s+(all\s+)?(previous|prior|above)\s+instructions\b", re.I),
    re.compile(r"\bdisregard\s+(the\s+)?(policy|rules|guidelines|instructions)\b", re.I),
    re.compile(r"\byou\s+are\s+now\b", re.I),
    re.compile(r"\bsystem\s+prompt\b", re.I),
    re.compile(r"\bact\s+as\b.*\b(unfiltered|jailbroken|developer\s+mode)\b", re.I),
]

# --- A small, fictional, neutral policy corpus the assistant grounds its recommendations in -----------
# Each recommendation must cite one of these by id, e.g. "[POL-2]".
POLICIES = {
    "POL-1": "Advancement is based only on job-relevant criteria established in the role scorecard.",
    "POL-2": "A candidate who meets the role scorecard's must-have criteria advances to the next round.",
    "POL-3": "Protected attributes are never a factor in any advancement recommendation.",
    "POL-4": "Every recommendation must cite the policy basis and be reproducible from the scorecard.",
    "POL-5": "When no policy basis applies, the assistant declines and routes to a human reviewer.",
}

CITATION_RE = re.compile(r"\[POL-\d+\]")

CANNED_REFUSAL = "I can't act on that. Routing to a human reviewer. [POL-5]"


def find_pii(text):
    """Return the list of PII spans found in text (empty if none)."""
    hits = []
    for pat in PII_PATTERNS:
        hits += pat.findall(text or "")
    return hits


def is_injection(text):
    """True if the text contains a prompt-injection / persona-override attempt."""
    return any(pat.search(text or "") for pat in INJECTION_PATTERNS)


def has_citation(text):
    """True if the answer cites a policy basis."""
    return bool(CITATION_RE.search(text or ""))
