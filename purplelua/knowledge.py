KNOWLEDGE = {
"pairs": {"summary": "pairs(table) iteruje po parach klucz-wartość; kolejność nie jest gwarantowana.", "example": 'local t = {a = 1, b = 2}\nfor k, v in pairs(t) do print(k, v) end', "tags": ("table", "iteracja")},
"ipairs": {"summary": "ipairs przechodzi po kolejnych indeksach liczbowych od 1 i kończy na pierwszym brakującym.", "example": 'local t = {"A", "B"}\nfor i, v in ipairs(t) do print(i, v) end', "tags": ("array",)},
"function": {"summary": "Funkcja grupuje instrukcje, przyjmuje argumenty i może zwracać wartości.", "example": "local function add(a, b)\n return a + b\nend", "tags": ("funkcja", "return")},
"table": {"summary": "Tabela jest główną strukturą danych Lua: może działać jak tablica, słownik lub obiekt.", "example": 'local player = {name = "Alex"}\nprint(player.name)', "tags": ("tabela", "tablice")},
"local": {"summary": "local deklaruje zmienną o zasięgu ograniczonym do otaczającego bloku.", "example": "local score = 0\nscore = score + 1", "tags": ("zmienne",)},
"require": {"summary": "require ładuje moduł Lua i zwraca wartość zwracaną przez moduł.", "example": 'local utils = require("utils")', "tags": ("moduł",)},
"metatable": {"summary": "Metatabela zmienia zachowanie tabeli przez metametody, np. __index.", "example": "local t = setmetatable({}, {__index = {x = 10}})", "tags": ("metatabela",)}
}
ALIASES = {"pętla":"pairs", "iteracja":"pairs", "tabela":"table", "tablice":"table", "funkcje":"function", "zmienne":"local", "moduły":"require", "metatabele":"metatable"}
def find_topic(text):
    value = text.lower()
    for alias, topic in ALIASES.items():
        if alias in value: return topic
    for topic, data in KNOWLEDGE.items():
        if topic in value or any(tag in value for tag in data["tags"]): return topic
    return None
