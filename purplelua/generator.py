"""Composable, offline Lua code generation from recognized project features."""
from pathlib import Path
from .request_parser import parse_request

COMPONENTS = {
    "inventory": r'''-- Inventory component
local Inventory = {}
Inventory.__index = Inventory
function Inventory.new(capacity)
    return setmetatable({capacity = capacity or __CAPACITY__, items = {}}, Inventory)
end
function Inventory:add(item, amount)
    amount = amount or 1
    if type(item) ~= "string" or item == "" or type(amount) ~= "number" or amount < 1 then
        return false, "Invalid item or amount"
    end
    local total = 0
    for _, count in pairs(self.items) do total = total + count end
    if total + amount > self.capacity then return false, "Inventory is full" end
    self.items[item] = (self.items[item] or 0) + amount
    return true
end
function Inventory:remove(item, amount)
    amount = amount or 1
    local count = self.items[item] or 0
    if type(amount) ~= "number" or amount < 1 or count < amount then
        return false, "Not enough items"
    end
    count = count - amount
    self.items[item] = count > 0 and count or nil
    return true
end
function Inventory:getItems()
    local copy = {}
    for name, count in pairs(self.items) do copy[name] = count end
    return copy
end
''',
    "commands": r'''-- Command registry component
local Commands = { registry = {} }
function Commands.register(name, callback)
    assert(type(name) == "string" and name ~= "", "invalid command name")
    assert(type(callback) == "function", "callback must be a function")
    Commands.registry[name] = callback
end
function Commands.execute(name, ...)
    local callback = Commands.registry[name]
    if not callback then return false, "Unknown command: " .. tostring(name) end
    return true, callback(...)
end
''',
    "config": r'''-- Configuration component (in-memory defaults; add a storage adapter if needed)
local Config = { values = { volume = 1, language = "pl" } }
function Config.get(key, fallback)
    local value = Config.values[key]
    if value == nil then return fallback end
    return value
end
function Config.set(key, value)
    assert(type(key) == "string" and key ~= "", "invalid config key")
    Config.values[key] = value
end
''',
    "logger": r'''-- Logger component
local Logger = {}
local function write(level, ...)
    local parts = {}
    for index = 1, select("#", ...) do
        parts[index] = tostring(select(index, ...))
    end
    print("[ " .. level .. " ] " .. table.concat(parts, " "))
end
function Logger.info(...) write("INFO", ...) end
function Logger.warn(...) write("WARN", ...) end
function Logger.error(...) write("ERROR", ...) end
''',
    "events": r'''-- Simple event bus
local Events = { listeners = {} }
function Events.on(name, callback)
    assert(type(callback) == "function", "callback must be a function")
    Events.listeners[name] = Events.listeners[name] or {}
    table.insert(Events.listeners[name], callback)
end
function Events.emit(name, ...)
    for _, callback in ipairs(Events.listeners[name] or {}) do callback(...) end
end
''',
    "state": r'''-- State machine component
local StateMachine = {}
StateMachine.__index = StateMachine
function StateMachine.new(initial)
    return setmetatable({current = initial, transitions = {}}, StateMachine)
end
function StateMachine:allow(from, to)
    self.transitions[from] = self.transitions[from] or {}
    self.transitions[from][to] = true
end
function StateMachine:change(nextState)
    if not (self.transitions[self.current] and self.transitions[self.current][nextState]) then
        return false, "Transition not allowed"
    end
    self.current = nextState
    return true
end
''',
    "save": r'''-- Save/load component. Load only save data created by your own application.
local Save = {}
local function serialize(value, depth)
    depth = depth or 0
    assert(depth < 20, "save data is too deeply nested")
    local kind = type(value)
    if kind == "number" or kind == "boolean" then return tostring(value) end
    if kind == "string" then return string.format("%q", value) end
    assert(kind == "table", "save data supports only tables, strings, numbers and booleans")
    local out = {"{"}
    for key, item in pairs(value) do
        out[#out + 1] = "[" .. serialize(key, depth + 1) .. "]=" .. serialize(item, depth + 1) .. ","
    end
    out[#out + 1] = "}"
    return table.concat(out)
end
function Save.encode(data) return "return " .. serialize(data) end
function Save.decode(source)
    local chunk, err = load(source, "save", "t", {})
    if not chunk then return nil, err end
    local ok, result = pcall(chunk)
    if not ok then return nil, result end
    if type(result) ~= "table" then return nil, "Save root must be a table" end
    return result
end
''',
}

EXPORTS = {
    "inventory": "Inventory",
    "commands": "Commands",
    "config": "Config",
    "logger": "Logger",
    "events": "Events",
    "state": "StateMachine",
    "save": "Save",
}

def generate_snippet(request):
    spec = parse_request(request)
    if not spec.features:
        brief = " ".join(request.replace("\\", " ").split())[:500]
        return (
            "-- Purple Lua AI: generic starter scaffold\n"
            "-- Original request: " + brief + "\n"
            "local App = {}\n\n"
            "function App.init()\n"
            "    -- TODO: implement requirements not covered by local components.\n"
            "end\n\n"
            "return App\n"
        )

    chunks = [
        "-- Generated by Purple Lua AI (offline rule-based composer).",
        "-- Review and adapt platform-specific APIs before running.",
    ]
    for feature in spec.features:
        component = COMPONENTS[feature]
        if feature == "inventory":
            component = component.replace("__CAPACITY__", str(spec.capacity or 20))
        chunks.append(component)
    exports = ", ".join(
        EXPORTS[feature] + " = " + EXPORTS[feature]
        for feature in spec.features
    )
    chunks.append("return { " + exports + " }")
    return "\n\n".join(chunks) + "\n"

def build_project(request, output_dir):
    root = Path(output_dir)
    if root.exists() and (not root.is_dir() or any(root.iterdir())):
        base = root
        number = 2
        while root.exists():
            root = base.with_name(f"{base.name}_{number}")
            number += 1
    root.mkdir(parents=True, exist_ok=True)
    spec = parse_request(request)
    (root / "main.lua").write_text(generate_snippet(request), encoding="utf-8")
    (root / "README.md").write_text(
        "# Purple Lua project\n\n"
        "Generated from a natural-language request by the offline rule-based composer.\n\n"
        f"Detected type: {spec.project_kind}\n\n"
        f"Recognized components: {', '.join(spec.features) if spec.features else 'generic starter scaffold'}\n\n"
        "This is not an LLM. Requirements outside the recognized components may need manual implementation.\n",
        encoding="utf-8",
    )
    return root
