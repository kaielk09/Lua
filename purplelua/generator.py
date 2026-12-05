from pathlib import Path
def generate_snippet(request):
    text = request.lower()
    if "ekwipun" in text or "inventory" in text:
        return '''local Inventory = {}
Inventory.__index = Inventory
function Inventory.new(capacity)
    return setmetatable({capacity = capacity or 20, items = {}}, Inventory)
end
function Inventory:add(item, amount)
    amount = amount or 1
    if type(item) ~= "string" or item == "" then return false, "Nieprawidłowa nazwa" end
    if type(amount) ~= "number" or amount < 1 then return false, "Nieprawidłowa ilość" end
    local total = 0
    for _, count in pairs(self.items) do total = total + count end
    if total + amount > self.capacity then return false, "Ekwipunek pełny" end
    self.items[item] = (self.items[item] or 0) + amount
    return true
end
function Inventory:remove(item, amount)
    amount = amount or 1
    local current = self.items[item] or 0
    if amount < 1 or current < amount then return false, "Brak przedmiotów" end
    self.items[item] = current - amount
    if self.items[item] == 0 then self.items[item] = nil end
    return true
end
return Inventory
'''
    if "komend" in text or "command" in text:
        return '''local Commands = {}
function Commands.register(name, callback)
    assert(type(name) == "string" and name ~= "", "invalid name")
    assert(type(callback) == "function", "callback must be a function")
    Commands[name] = callback
end
function Commands.execute(name, ...)
    local callback = Commands[name]
    if not callback then return false, "Unknown command" end
    return true, callback(...)
end
return Commands
'''
    return None
def build_project(request, output_dir):
    code = generate_snippet(request)
    if code is None: raise ValueError("Obsługiwane szablony: ekwipunek i system komend.")
    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)
    (root/"main.lua").write_text(code, encoding="utf-8")
    (root/"README.md").write_text("# Projekt Lua\n\nLokalny szablon Purple Lua AI.\n", encoding="utf-8")
    return root
