import tempfile
import unittest
from pathlib import Path
from purplelua.engine import PurpleLuaEngine
from purplelua.analyzer import analyze
from purplelua.generator import generate_snippet, build_project
class EngineTests(unittest.TestCase):
    def setUp(self): self.engine = PurpleLuaEngine()
    def test_pairs(self): self.assertIn("pairs(table)", self.engine.respond("Wyjaśnij pairs"))
    def test_unknown(self): self.assertIn("Nie rozpoznaję", self.engine.respond("nieznany temat"))
    def test_unclosed_bracket(self):
        self.assertTrue(any("Niezamknięty nawias" in x.message for x in analyze("local x = (1")))
    def test_template(self): self.assertIn("function Inventory:add", generate_snippet("ekwipunek"))
    def test_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue((Path(build_project("ekwipunek", tmp))/"main.lua").is_file())
if __name__ == "__main__": unittest.main()
