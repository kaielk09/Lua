from pathlib import Path
from .intent import classify
from .knowledge import KNOWLEDGE, find_topic
from .planner import plan
from .generator import generate_snippet
from .request_parser import parse_request
from .analyzer import analyze, format_report

class PurpleLuaEngine:
    name = "Purple Lua AI"
    version = "1.1.0"

    def respond(self, text):
        intent = classify(text)
        if intent.name == "help":
            return ("Opisz własnymi słowami, co chcesz stworzyć. Silnik rozpoznaje "
                    "komponenty, układa plan i generuje kod. Skróty: /build, "
                    "/analyze, /help, /clear, /exit.")
        if intent.name == "analyze":
            return "Podaj plik: /analyze nazwa.lua"
        if intent.name == "fix":
            return "Użyj: python main.py fix nazwa.lua --dry-run. Dostępne poprawki są ograniczone."
        if intent.name in ("build", "generate"):
            spec = parse_request(text)
            code = generate_snippet(text)
            recognized = ", ".join(spec.features) if spec.features else "brak rozpoznanych komponentów"
            return (
                f"Analiza polecenia: {recognized}.\n"
                "Plan:\n- " + "\n- ".join(plan(text)) +
                "\n\nWygenerowany kod Lua:\n" + code +
                ("\nUwaga: to ogólny szkielet. Szczegóły spoza lokalnych komponentów wymagają implementacji."
                 if not spec.features else
                 "\nSprawdź kod i dostosuj integracje do konkretnego środowiska Lua.")
            )
        topic = find_topic(text)
        if topic:
            item = KNOWLEDGE[topic]
            return f"{topic}: {item['summary']}\nPrzykład Lua:\n{item['example']}"
        if intent.name == "question":
            return ("Nie znalazłem pewnej odpowiedzi w lokalnej bazie wiedzy. "
                    "Jeśli chcesz stworzyć funkcję, opisz ją normalnymi słowami, np. „Zrób mi…”. "
                    "Nie będę zgadywać nieznanych API.")
        return "Napisz, co chcesz stworzyć lub wyjaśnić."

    def analyze_file(self, path):
        file = Path(path)
        if not file.is_file():
            raise FileNotFoundError(f"Nie znaleziono pliku: {file}")
        if file.suffix.lower() != ".lua":
            raise ValueError("Oczekiwany plik .lua")
        issues = analyze(file.read_text(encoding="utf-8"))
        return issues, format_report(issues)

    def fix_file(self, path, dry_run=True):
        file = Path(path)
        if not file.is_file():
            raise FileNotFoundError(f"Nie znaleziono pliku: {file}")
        if file.suffix.lower() != ".lua":
            raise ValueError("Oczekiwany plik .lua")
        source = file.read_text(encoding="utf-8")
        fixed = "\n".join(line.rstrip() for line in source.splitlines())
        if source.endswith("\n"):
            fixed += "\n"
        changed = fixed != source
        if changed and not dry_run:
            file.write_text(fixed, encoding="utf-8")
        return changed, fixed
