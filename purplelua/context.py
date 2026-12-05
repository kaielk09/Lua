import json
from pathlib import Path
class ContextManager:
    def __init__(self, path=None):
        self.path = Path(path) if path else Path.home()/".purplelua"/"context.json"
    def load(self):
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            return data if isinstance(data, dict) else {"history":[]}
        except (OSError, ValueError):
            return {"history":[]}
    def remember(self, user_text, response):
        data = self.load()
        history = data.setdefault("history", [])
        history.append({"user":user_text[:2000], "assistant":response[:4000]})
        data["history"] = history[-20:]
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    def recent(self, limit=5):
        return self.load().get("history", [])[-limit:]
