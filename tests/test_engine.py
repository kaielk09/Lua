import tempfile
import unittest
from pathlib import Path
from purplelua.engine import PurpleLuaEngine
from purplelua.analyzer import analyze
from purplelua.generator import generate_snippet, build_project
from purplelua.request_parser import parse_request

class EngineTests(unittest.TestCase):
    def setUp(self):
        self.engine = PurpleLuaEngine()

    def test_pairs(self):
        self.assertIn("pairs(table)", self.engine.respond("Wyjaśnij pairs"))

    def test_unknown(self):
        self.assertIn("Nie znalazłem", self.engine.respond("nieznany temat"))

    def test_unclosed_bracket(self):
        self.assertTrue(any("Niezamknięty nawias" in x.message for x in analyze("local x = (1")))

    def test_inventory_template(self):
        self.assertIn("function Inventory:add", generate_snippet("Zrób ekwipunek"))

    def test_free_form_multiple_components(self):
        code = generate_snippet("Zrób mi grę survival z ekwipunkiem, zapisem postępu i systemem zdarzeń")
        self.assertIn("Inventory", code)
        self.assertIn("Save", code)
        self.assertIn("Events", code)

    def test_inventory_capacity(self):
        self.assertEqual(parse_request("Stwórz ekwipunek z 40 slotami").capacity, 40)

    def test_generic_prompt_kept_in_scaffold(self):
        code = generate_snippet("Zrób system teleportacji z portalami")
        self.assertIn("system teleportacji", code)
        self.assertIn("TODO", code)

    def test_project_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = build_project("ekwipunek", Path(tmp) / "project")
            (first / "main.lua").write_text("KEEP", encoding="utf-8")
            second = build_project("system komend", Path(tmp) / "project")
            self.assertNotEqual(first, second)
            self.assertEqual((first / "main.lua").read_text(encoding="utf-8"), "KEEP")
            self.assertTrue((second / "main.lua").is_file())

if __name__ == "__main__":
    unittest.main()
