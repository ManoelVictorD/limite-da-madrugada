import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'src'))
import unittest

from limite_madrugada import avaliar


class TestLimite(unittest.TestCase):
    def test_teto_pf(self):
        r = avaliar({"recebido": 10000})
        self.assertEqual((r["liberado_agora"], r["retido_ate_dia_util_6h"]),
                         (7000.0, 3000.0))

    def test_ja_usado_consome_teto(self):
        self.assertEqual(avaliar({"recebido": 5000, "ja_usado": 6000})
                         ["liberado_agora"], 1000.0)

    def test_horario_comercial_libera(self):
        r = avaliar({"recebido": 10000, "fora_do_horario": False})
        self.assertEqual(r["retido_ate_dia_util_6h"], 0.0)

    def test_teto_pj(self):
        self.assertEqual(avaliar({"recebido": 40000, "pessoa": "juridica"})
                         ["liberado_agora"], 30000.0)

    def test_sinais(self):
        r = avaliar({"recebido": 10,
                     "mensagem": "urgencia para destravar, pede codigo"})
        self.assertEqual(len(r["sinais_de_golpe"]), 2)
        self.assertIn("Falso aviso", r["veredito"])

    def test_invalido(self):
        self.assertFalse(avaliar({"recebido": -1})["ok"])
