import json
import os
import random
import time
import unittest

from src.grafo import Grafo, complemento
from src.reducoes import clique_maxima, cobertura_minima
from src.solver import ci_backtracking, ci_forca_bruta
from src.verificadores import eh_clique, eh_cobertura, eh_independente

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(RAIZ, "instancias", "publicas")
LIMITE = os.path.join(RAIZ, "instancias", "casos_limite")


def prazo(s=30):
    return time.perf_counter() + s


class TestVerificadores(unittest.TestCase):
    def setUp(self):
        self.g = Grafo.de_arquivo(os.path.join(RAIZ, "instancias", "predio_exemplo.txt"))

    def test_exemplo(self):
        self.assertTrue(eh_independente(self.g, [0, 3, 4, 7]))
        self.assertFalse(eh_independente(self.g, [0, 1]))
        self.assertTrue(eh_cobertura(self.g, [1, 2, 5, 6]))
        self.assertFalse(eh_cobertura(self.g, [1, 2, 5]))
        self.assertTrue(eh_clique(self.g, [0, 1, 2]))
        self.assertFalse(eh_clique(self.g, [0, 1, 3]))

    def test_vazio_e_invalidos(self):
        self.assertTrue(eh_independente(self.g, []))
        self.assertTrue(eh_clique(self.g, []))
        self.assertFalse(eh_cobertura(self.g, []))
        self.assertFalse(eh_independente(self.g, [0, 0]))
        self.assertFalse(eh_independente(self.g, [99]))


class TestSolver(unittest.TestCase):
    def test_exemplo(self):
        g = Grafo.de_arquivo(os.path.join(RAIZ, "instancias", "predio_exemplo.txt"))
        for s in (ci_forca_bruta, ci_backtracking):
            self.assertEqual(len(s(g, prazo()).vertices), 4)
        self.assertEqual(len(cobertura_minima(g, ci_backtracking, prazo()).vertices), 4)
        self.assertEqual(len(clique_maxima(g, ci_backtracking, prazo()).vertices), 3)

    def test_casos_limite(self):
        esperado = {"um_vertice.txt": (1, 0, 1), "sem_arestas.txt": (5, 0, 1),
                    "completo_k5.txt": (1, 4, 5)}   # (alpha, tau, omega)
        for nome, (a, t, w) in esperado.items():
            g = Grafo.de_arquivo(os.path.join(LIMITE, nome))
            for s in (ci_forca_bruta, ci_backtracking):
                self.assertEqual(len(s(g, prazo()).vertices), a, nome)
                self.assertEqual(len(cobertura_minima(g, s, prazo()).vertices), t, nome)
                self.assertEqual(len(clique_maxima(g, s, prazo()).vertices), w, nome)

    def test_grafo_vazio(self):
        g = Grafo(0)
        self.assertEqual(ci_forca_bruta(g, prazo()).vertices, [])
        self.assertEqual(ci_backtracking(g, prazo()).vertices, [])

    def test_fb_igual_bt_aleatorios(self):
        rnd = random.Random(7)
        for _ in range(120):
            n = rnd.randint(0, 13)
            p = rnd.choice([0, 0.1, 0.3, 0.5, 0.8, 1])
            g = Grafo(n, [(u, v) for u in range(n) for v in range(u + 1, n)
                          if rnd.random() < p])
            a, b = ci_forca_bruta(g, prazo()), ci_backtracking(g, prazo())
            self.assertEqual(len(a.vertices), len(b.vertices))
            self.assertTrue(eh_independente(g, b.vertices))
            self.assertEqual(a.nos, 2 ** n)

    def test_prazo_excedido(self):
        g = Grafo.de_arquivo(os.path.join(PUB, "g_n60_p05_1.txt"))
        self.assertTrue(ci_forca_bruta(g, time.perf_counter() - 1).excedido)


class TestGabarito(unittest.TestCase):
    def test_instancias_publicas(self):
        with open(os.path.join(PUB, "gabarito_publico.json")) as f:
            gab = json.load(f)
        for nome, d in gab.items():
            g = Grafo.de_arquivo(os.path.join(PUB, nome))
            rs = [(ci_backtracking, "bt")] + ([(ci_forca_bruta, "fb")] if d["n"] <= 15 else [])
            for s, rot in rs:
                with self.subTest(nome=nome, metodo=rot):
                    r = s(g, prazo())
                    self.assertEqual(len(r.vertices), d["ci"])
                    self.assertTrue(eh_independente(g, r.vertices))
                    r = cobertura_minima(g, s, prazo())
                    self.assertEqual(len(r.vertices), d["cv"])
                    self.assertTrue(eh_cobertura(g, r.vertices))
                    r = clique_maxima(g, s, prazo())
                    self.assertEqual(len(r.vertices), d["clique"])
                    self.assertTrue(eh_clique(g, r.vertices))


if __name__ == "__main__":
    unittest.main()
