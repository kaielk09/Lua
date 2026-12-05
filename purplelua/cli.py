import argparse
import sys
from .engine import PurpleLuaEngine
from .generator import build_project
from .context import ContextManager
def make_parser():
    parser = argparse.ArgumentParser(prog="purplelua", description="Purple Lua AI — lokalny asystent Lua")
    sub = parser.add_subparsers(dest="command")
    chat = sub.add_parser("chat"); chat.add_argument("text", nargs="+")
    explain = sub.add_parser("explain"); explain.add_argument("topic", nargs="+")
    analyze = sub.add_parser("analyze"); analyze.add_argument("file")
    fix = sub.add_parser("fix"); fix.add_argument("file"); fix.add_argument("--dry-run", action="store_true")
    build = sub.add_parser("build"); build.add_argument("request", nargs="+"); build.add_argument("--output", default="purplelua_project")
    sub.add_parser("about")
    return parser
def main(argv=None):
    args = make_parser().parse_args(argv)
    engine = PurpleLuaEngine()
    if args.command == "chat":
        question = " ".join(args.text); answer = engine.respond(question); print(answer)
        ContextManager().remember(question, answer)
    elif args.command == "explain": print(engine.respond("wyjaśnij " + " ".join(args.topic)))
    elif args.command == "analyze":
        try: print(engine.analyze_file(args.file)[1])
        except (OSError, ValueError) as exc: print(f"Błąd: {exc}", file=sys.stderr); return 2
    elif args.command == "fix":
        try:
            changed, result = engine.fix_file(args.file, args.dry_run)
            if changed:
                print("Wykryto końcowe białe znaki.")
                if args.dry_run: print(result)
                else: print("Zapisano poprawkę.")
            else: print("Brak obsługiwanych poprawek.")
        except (OSError, ValueError) as exc: print(f"Błąd: {exc}", file=sys.stderr); return 2
    elif args.command == "build":
        try: print(f"Projekt zapisano w: {build_project(' '.join(args.request), args.output).resolve()}")
        except (OSError, ValueError) as exc: print(f"Błąd: {exc}", file=sys.stderr); return 2
    elif args.command == "about":
        print(f"{engine.name} v{engine.version}\nLokalny silnik regułowy: bez API, modeli i trenowania.")
    else: make_parser().print_help()
    return 0
