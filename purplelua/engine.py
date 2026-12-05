from pathlib import Path
from .intent import classify
from .knowledge import KNOWLEDGE, find_topic
from .planner import plan
from .generator import generate_snippet
from .analyzer import analyze, format_report
class PurpleLuaEngine:
    name = "Purple Lua AI"
    version = "1.0.0"
    def respond(self, text):
        intent = classify(text)
        if intent.name == "help":
            return "Funkcje: wyjaśnianie Lua, analiza plików, szablony kodu i plany projektów. Użyj about."
        if intent.name == "analyze": return "Użyj: python main.py analyze nazwa.lua"
        if intent.name == "fix": return "Użyj: python main.py fix nazwa.lua --dry-run. Poprawki są ograniczone."
        if intent.name == "build":
            return "Plan projektu:\n- " + "\n- ".join(plan(text)) + "\nObsługiwane szablony: ekwipunek i system komend."
        if intent.name == "generate":
            code = generate_snippet(text)
            return "Kod z lokalnego szablonu:\n\n" + code if code else "Brak pasującego szablonu. Obsługuję ekwipunek i system komend."
        topic = find_topic(text)
        if topic:
            item = KNOWLEDGE[topic]
            return f"{topic}: {item['summary']}\nPrzykład Lua:\n{item['example']}"
        return "Nie rozpoznaję tego zagadnienia w lokalnej bazie. Zapytaj o pairs, ipairs, funkcje, tabele, local, require lub metatables. To silnik regułowy, nie LLM — nie będę zgadywać."
    def analyze_file(self, path):
        file = Path(path)
        if not file.is_file(): raise FileNotFoundError(f"Nie znaleziono pliku: {file}")
        if file.suffix.lower() != ".lua": raise ValueError("Oczekiwany plik .lua")
        issues = analyze(file.read_text(encoding="utf-8"))
        return issues, format_report(issues)
    def fix_file(self, path, dry_run=True):
        file = Path(path)
        if not file.is_file(): raise FileNotFoundError(f"Nie znaleziono pliku: {file}")
        source = file.read_text(encoding="utf-8")
        fixed = "\n".join(line.rstrip() for line in source.splitlines())
        changed = fixed != source.rstrip("\n")
        if changed and not dry_run: file.write_text(fixed + "\n", encoding="utf-8")
        return changed, fixed
