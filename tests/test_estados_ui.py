"""Estados da interface e QA visual do Limite da Madrugada."""
import pathlib
import unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent


class TestEstadosUi(unittest.TestCase):
    def test_carregando_vazio_e_erro_nomeados(self):
        app = (RAIZ / "assets/app.js").read_text(encoding="utf-8")
        html = (RAIZ / "index.html").read_text(encoding="utf-8")
        self.assertIn("Carregando a conferência", app)
        self.assertIn("requestAnimationFrame", app)
        self.assertIn("Nenhuma conferência ainda", html)
        self.assertIn("erro", app)

    def test_screenshot_desktop_tablet_mobile_no_gate(self):
        gate = (RAIZ / "scripts/gate-visual.mjs").read_text(encoding="utf-8")
        for rotulo in ("desktop", "tablet", "celular", "screenshot"):
            self.assertIn(rotulo, gate)
        self.assertTrue((RAIZ / "tests/visual/baseline-desktop.png").exists())


if __name__ == "__main__":
    unittest.main()
