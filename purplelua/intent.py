import re
from dataclasses import dataclass

@dataclass(frozen=True)
class Intent:
    name: str
    confidence: float
    target: str = ""

PATTERNS = [
    ("analyze", (r"\banaly[sz]", r"\bsprawd[zź]", r"\bzbadaj", r"\bprzejrzyj")),
    ("fix", (r"\bnapraw", r"\bpopraw", r"\bfix\b", r"\busuń błęd")),
    ("build", (r"\bstw[oó]rz projekt", r"\bzbuduj", r"\bzrób mi projekt", r"\bcały projekt")),
    ("explain", (r"\bwyjaśnij", r"\bco to jest", r"\bjak działa", r"\bwytłumacz", r"\bexplain\b")),
    ("generate", (r"\bnapisz", r"\bwygeneruj", r"\bstw[oó]rz", r"\bzrób", r"\bdodaj", r"\bzaimplementuj", r"\bzaprogramuj", r"\bpotrzebuję")),
    ("help", (r"\bpomoc\b", r"\bhelp\b", r"\bkomendy\b")),
]

def classify(text):
    value = text.strip().lower()
    if not value:
        return Intent("unknown", 0.0, "")
    for name, patterns in PATTERNS:
        if any(re.search(pattern, value) for pattern in patterns):
            return Intent(name, 0.9, value)
    return Intent("question", 0.4, value)
