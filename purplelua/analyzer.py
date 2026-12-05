import re
from dataclasses import dataclass
@dataclass
class Issue:
    line: int
    severity: str
    message: str
def analyze(source):
    issues, stack = [], []
    pairs = {")":"(", "]":"[", "}":"{"}
    quote = None
    escaped = False
    for line_no, line in enumerate(source.splitlines(), 1):
        clean = re.sub(r"--.*$", "", line)
        for ch in clean:
            if quote:
                if escaped: escaped = False
                elif ch == "\\": escaped = True
                elif ch == quote: quote = None
                continue
            if ch in ("'", '"'): quote = ch
            elif ch in "([{": stack.append((ch, line_no))
            elif ch in ")]}":
                if not stack or stack[-1][0] != pairs[ch]:
                    issues.append(Issue(line_no, "error", f"Niedopasowany znak {ch}."))
                else: stack.pop()
        if "TODO" in clean: issues.append(Issue(line_no, "info", "Znaleziono TODO."))
        if re.search(r"\bprint\s*\(\s*\)", clean):
            issues.append(Issue(line_no, "warning", "print() nie ma argumentu."))
    if quote: issues.append(Issue(max(1, len(source.splitlines())), "error", "Niezamknięty napis."))
    for opener, number in stack: issues.append(Issue(number, "error", f"Niezamknięty nawias {opener}."))
    if not source.strip(): issues.append(Issue(1, "warning", "Plik jest pusty."))
    return issues
def format_report(issues):
    if not issues: return "Nie wykryto problemów przez dostępne reguły; to nie gwarantuje pełnej poprawności."
    return "\n".join(f"[{x.severity.upper()}] linia {x.line}: {x.message}" for x in issues)
