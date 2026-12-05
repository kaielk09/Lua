def plan(task):
    text = task.lower()
    if any(x in text for x in ("ekwipun", "inventory", "item")):
        return ["Zdefiniuj strukturę danych przedmiotów.", "Dodaj dodawanie i usuwanie.", "Dodaj limit pojemności i walidację.", "Dodaj przykład i testy."]
    if any(x in text for x in ("komend", "command", "chat")):
        return ["Zdefiniuj format komend.", "Dodaj rejestr komend.", "Dodaj walidację argumentów.", "Dodaj przykłady i testy."]
    return ["Doprecyzuj wymagania.", "Podziel funkcje na moduły.", "Zaimplementuj moduły.", "Dodaj testy i instrukcję."]
