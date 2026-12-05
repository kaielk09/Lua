"""Colorful interactive terminal for Windows CMD, PowerShell, Linux and Termux."""
import argparse
import os
import sys
from .engine import PurpleLuaEngine
from .generator import build_project, generate_snippet
from .context import ContextManager

class Colors:
    def __init__(self, enabled=True):
        self.enabled = enabled and (sys.stdout.isatty() or os.getenv("FORCE_COLOR") == "1") and os.getenv("NO_COLOR") is None
    def paint(self, value, code):
        return f"\033[{code}m{value}\033[0m" if self.enabled else value
    def title(self, x): return self.paint(x, "1;95")
    def prompt(self, x): return self.paint(x, "1;96")
    def user(self, x): return self.paint(x, "1;94")
    def answer(self, x): return self.paint(x, "92")
    def info(self, x): return self.paint(x, "90")
    def error(self, x): return self.paint(x, "1;91")
    def code(self, x): return self.paint(x, "93")

BANNER = r"""
 ____ urple Lua AI
|  _ \ _   _ _ __ _ __ | | ___
| |_) | | | | '__| '_ \| |/ _ \
|  __/| |_| | |  | |_) | |  __/
|_|    \__,_|_|  | .__/|_|\___|
                 |_|
"""

def show_help(colors):
    lines = [
        ("Wpisz zwykłe pytanie", "np. wyjaśnij pairs"),
        ("Generowanie kodu", "napisz kod ekwipunku"),
        ("Budowanie projektu", "/build system ekwipunku"),
        ("Analiza pliku", "/analyze player.lua"),
        ("Historia", "/history"),\n        ("Pomoc", "/help"),
        ("Wyjście", "/exit"),
    ]
    for label, example in lines:
        print(f"  {colors.title(label):<30} {colors.info(example)}")

def interactive(no_color=False):
    colors = Colors(not no_color)
    engine = PurpleLuaEngine()
    memory = ContextManager()
    print(colors.title(BANNER))
    print(colors.info("LOKALNY SILNIK • BEZ API • BEZ MODELI • CMD / POWERSHELL / LINUX / TERMUX"))
    print(colors.info("Wpisuj pytania lub polecenia. /help pokazuje skróty. /exit kończy."))
    while True:
        try:
            raw = input(colors.prompt("\nPurpleLua > ")).strip()
        except (EOFError, KeyboardInterrupt):
            print("\n" + colors.info("Zakończono sesję."))
            return 0
        if not raw:
            continue
        low = raw.lower()
        if low in ("/exit", "exit", "quit", "/quit"):
            print(colors.info("Do zobaczenia!"))
            return 0
        if low in ("/help", "help", "?"):
            show_help(colors)
            continue
        if low == "/clear":
            os.system("cls" if os.name == "nt" else "clear")
            continue
        if low == "/history":
            history = memory.recent(10)
            if not history:
                print(colors.info("Historia jest pusta."))
            for item in history:
                print(colors.user("> " + item.get("user", "")))
                print(colors.info(item.get("assistant", "")[:700]))
            continue
        if low.startswith("/build "):
            request = raw[7:].strip()
            try:
                folder = "purplelua_project"
                path = build_project(request, folder)
                print(colors.answer(f"✓ Projekt zapisany: {path.resolve()}"))
                print(colors.info("Pliki: main.lua, README.md"))
            except (OSError, ValueError) as exc:
                print(colors.error(f"Błąd: {exc}"))
            continue
        if low.startswith("/analyze "):
            path = raw[9:].strip()
            try:
                _, report = engine.analyze_file(path)
                print(colors.answer(report))
            except (OSError, ValueError) as exc:
                print(colors.error(f"Błąd: {exc}"))
            continue
        if low.startswith("/generate "):
            request = raw[10:].strip()
            code = generate_snippet(request)
            if code:
                print(colors.code(code))
            else:
                print(colors.error("Nie ma jeszcze szablonu dla tego rodzaju kodu."))
            continue
        answer = engine.respond(raw)
        print(colors.answer(answer))
        memory.remember(raw, answer)

def make_parser():
    parser = argparse.ArgumentParser(prog="purplelua", description="Purple Lua AI — lokalny asystent Lua")
    parser.add_argument("--no-color", action="store_true", help="wyłącz kolory terminala")
    sub = parser.add_subparsers(dest="command")
    chat = sub.add_parser("chat", help="zadaj pytanie"); chat.add_argument("text", nargs="+")
    explain = sub.add_parser("explain", help="wyjaśnij pojęcie"); explain.add_argument("topic", nargs="+")
    analyze = sub.add_parser("analyze", help="analizuj plik Lua"); analyze.add_argument("file")
    fix = sub.add_parser("fix", help="usuń końcowe białe znaki"); fix.add_argument("file"); fix.add_argument("--dry-run", action="store_true")
    build = sub.add_parser("build", help="utwórz projekt z szablonu"); build.add_argument("request", nargs="+"); build.add_argument("--output", default="purplelua_project")
    generate = sub.add_parser("generate", help="wygeneruj kod z lokalnego szablonu"); generate.add_argument("request", nargs="+")
    sub.add_parser("about", help="informacje o silniku")
    return parser

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        return interactive()
    args = make_parser().parse_args(argv)
    colors = Colors(not args.no_color)
    engine = PurpleLuaEngine()
    if args.command == "chat":
        question = " ".join(args.text); answer = engine.respond(question); print(answer)
        ContextManager().remember(question, answer)
    elif args.command == "explain": print(engine.respond("wyjaśnij " + " ".join(args.topic)))
    elif args.command == "generate":
        code = generate_snippet(" ".join(args.request))
        if code: print(code)
        else: print(colors.error("Brak pasującego szablonu.")); return 1
    elif args.command == "analyze":
        try: print(engine.analyze_file(args.file)[1])
        except (OSError, ValueError) as exc: print(colors.error(f"Błąd: {exc}"), file=sys.stderr); return 2
    elif args.command == "fix":
        try:
            changed, result = engine.fix_file(args.file, args.dry_run)
            if changed:
                print("Wykryto końcowe białe znaki.")
                if args.dry_run: print(result)
                else: print("Zapisano poprawkę.")
            else: print("Brak obsługiwanych poprawek.")
        except (OSError, ValueError) as exc: print(colors.error(f"Błąd: {exc}"), file=sys.stderr); return 2
    elif args.command == "build":
        try: print(f"Projekt zapisano w: {build_project(' '.join(args.request), args.output).resolve()}")
        except (OSError, ValueError) as exc: print(colors.error(f"Błąd: {exc}"), file=sys.stderr); return 2
    elif args.command == "about":
        print(f"{engine.name} v{engine.version}\nLokalny silnik regułowy: bez API, modeli i trenowania.")
    else:
        return interactive(no_color=args.no_color)
    return 0
