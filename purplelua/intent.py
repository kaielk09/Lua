import re
from dataclasses import dataclass
@dataclass(frozen=True)
class Intent:
    name: str
    confidence: float
    target: str = ""
PATTERNS = [
("analyze", (r"\banaly[sz]", r"\bsprawd[zź]", r"\bzbadaj")),
("fix", (r"\bnapraw", r"\bpopraw kod", r"\bfix\b")),
("build", (r"\bstw[oó]rz projekt", r"\bwygeneruj projekt", r"\bzbuduj")),
("explain", (r"\bwyjaśnij", r"\bco to jest", r"\bjak działa", r"\bexplain\b")),
("generate", (r"\bnapisz", r"\bwygeneruj kod", r"\bstw[oó]rz kod")),
("help", (r"\bpomoc\b", r"\bhelp\b", r"\bkomendy\b"))]
def classify(text):
    value = text.strip().lower()
    for name, patterns in PATTERNS:
        if any(re.search(p, value) for p in patterns): return Intent(name, 0.9, value)
    return Intent("question" if value else "unknown", 0.4 if value else 0.0, value)
