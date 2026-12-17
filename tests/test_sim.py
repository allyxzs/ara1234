import json, pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
from quality_sim.core import demo, simulate, grafico_svg
from quality_sim.web import DICIONARIOS, pagina_html
ROOT = pathlib.Path(__file__).resolve().parent.parent
class TestCore(unittest.TestCase):
    def test_demo_cheapest(self):
        r = demo(); self.assertEqual(r["summary"]["cheapest"], "Process fix + sampling")
        self.assertEqual(r["items"][0]["band"], "cheapest"); self.assertEqual(r["items"][0]["score"], 100.0)
    def test_sorted_by_cost(self):
        costs = [i["totalQualityCost"] for i in demo()["items"]]
        self.assertEqual(costs, sorted(costs))
    def test_math(self):
        r = simulate({"scenarios": [{"name": "x", "unitsPerMonth": 1000, "defectRatePct": 10,
            "reworkSharePct": 50, "reworkCostPerUnit": 2, "scrapCostPerUnit": 10, "inspectionCostPerMonth": 100}]})
        it = r["items"][0]
        self.assertEqual((it["defects"], it["reworkUnits"], it["scrapUnits"]), (100.0, 50.0, 50.0))
        self.assertEqual(it["totalQualityCost"], 700.0)
    def test_validation(self):
        with self.assertRaises(ValueError): simulate({"scenarios": []})
        with self.assertRaises(ValueError):
            simulate([{"name": "x", "unitsPerMonth": 0, "defectRatePct": 1, "reworkSharePct": 1,
                       "reworkCostPerUnit": 1, "scrapCostPerUnit": 1, "inspectionCostPerMonth": 0}])
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg()); self.assertIn("Process fix", grafico_svg())
class TestI18n(unittest.TestCase):
    def test_dict_keys_equal(self):
        en = set(DICIONARIOS["en"])
        self.assertEqual(set(DICIONARIOS["pt"]), en); self.assertEqual(set(DICIONARIOS["es"]), en)
        for d in DICIONARIOS.values():
            for v in d.values(): self.assertTrue(str(v).strip())
    def test_html_trilingual(self):
        html = pagina_html()
        for l in ("en", "pt", "es"): self.assertIn(f'data-lang="{l}"', html)
        self.assertIn('localStorage.getItem("ara1234-lang") || "en"', html)
        self.assertIn('localStorage.setItem("ara1234-lang"', html)
        self.assertIn('<html lang="en">', html)
        self.assertNotIn("https://", html.replace("http://127.0.0.1", ""))
    def test_readmes(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            text = (ROOT / f).read_text(encoding="utf-8")
            for o in ("README.md", "README.pt-BR.md", "README.es.md"):
                if o != f: self.assertIn(o, text[:1200])
            self.assertIn("assets/demo.gif", text); self.assertIn("127.0.0.1:12340", text)
if __name__ == "__main__": unittest.main()
