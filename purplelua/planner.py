from .request_parser import parse_request

def plan(task):
    spec = parse_request(task)
    labels = {
        "inventory": "Utwórz strukturę ekwipunku, limity oraz dodawanie i usuwanie przedmiotów.",
        "commands": "Zarejestruj komendy i zweryfikuj argumenty.",
        "config": "Zdefiniuj domyślne ustawienia i dostęp do konfiguracji.",
        "logger": "Dodaj logger z poziomami INFO, WARN i ERROR.",
        "events": "Dodaj rejestrację odbiorców i emitowanie zdarzeń.",
        "state": "Zdefiniuj dozwolone przejścia między stanami.",
        "save": "Dodaj kodowanie i odczyt danych zapisu z walidacją.",
    }
    steps = [labels[name] for name in spec.features]
    if not steps:
        steps = [
            "Zachowaj oryginalny opis jako wymagania projektu.",
            "Utwórz ogólny szkielet modułu Lua.",
            "Ręcznie uzupełnij zachowanie spoza lokalnych komponentów.",
        ]
    steps.extend([
        "Dostosuj kod do używanego środowiska Lua.",
        "Uruchom testy w docelowym środowisku i popraw problemy.",
    ])
    return steps
