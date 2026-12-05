"""Rule-based extraction of Lua project requirements from free-form requests.

This is deliberately transparent: it recognizes reusable building blocks and
preserves the full prompt rather than pretending to understand arbitrary semantics.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class RequestSpec:
    original: str
    features: tuple[str, ...]
    capacity: int | None
    project_kind: str

FEATURES = {
    "inventory": ("ekwipun", "inventory", "plecak", "slot"),
    "commands": ("komend", "command", "polecen"),
    "config": ("konfigurac", "ustawien", "config", "settings"),
    "logger": ("logowanie", "logger", "logi", "dziennik"),
    "events": ("zdarzen", "zdarze", "event", "wydarzen", "sygnał"),
    "state": ("maszyn stan", "state machine", "stany", "stanów"),
    "save": ("zapis", "save", "wczytaj", "load", "postęp", "postep"),
}

def parse_request(text: str) -> RequestSpec:
    value = text.lower()
    found = []
    for feature, aliases in FEATURES.items():
        if any(alias in value for alias in aliases):
            found.append(feature)

    capacity = None
    if "inventory" in found:
        import re
        match = re.search(r"(\d{1,4})\s*(?:slot|miejsc|przedmiot)", value)
        if match:
            capacity = max(1, min(1000, int(match.group(1))))

    if any(word in value for word in ("gra", "game", "survival", "rpg")):
        kind = "gra"
    elif "roblox" in value:
        kind = "roblox"
    else:
        kind = "lua"

    return RequestSpec(text.strip(), tuple(found), capacity, kind)
