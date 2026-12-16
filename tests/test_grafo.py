import os
import unittest

from src.grafo import Grafo, complemento, complemento_por_lista

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXEMPLO = os.path.join(RAIZ, "instancias", "predio_exemplo.txt")
LIMITE = os.path.join(RAIZ, "instancias", "casos_limite")

ARESTAS_EXEMPLO = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (2, 4),
                   (3, 5), (4, 5), (4, 6), (5, 7), (6, 7)]


class TestLeitura(unittest.TestCase):
    def test_exemplo_do_enunciado(self):
        g = Grafo.de_arquivo(EXEMPLO)
        self.assertEqual((g.n, g.m), (8, 11))
        self.assertEqual(g.arestas(), sorted(ARESTAS_EXEMPLO))

    def test_casos_limite(self):
        g = Grafo.de_arquivo(os.path.join(LIMITE, "um_vertice.txt"))
        self.assertEqual((g.n, g.m), (1, 0))
        g = Grafo.de_arquivo(os.path.join(LIMITE, "sem_arestas.txt"))
        self.assertEqual((g.n, g.m), (5, 0))
        g = Grafo.de_arquivo(os.path.join(LIMITE, "completo_k5.txt"))
        self.assertEqual((g.n, g.m), (5, 10))


class TestRepresentacoes(unittest.TestCase):
    def test_tres_representacoes_consistentes(self):
        g = Grafo.de_arquivo(EXEMPLO)
        for u in range(g.n):
            da_lista = set(g.adj[u])
            da_matriz = {v for v in range(g.n) if g.matriz[u][v]}
            da_mascara = {v for v in range(g.n) if (g.adj_mask[u] >> v) & 1}
            self.assertEqual(da_lista, da_matriz)
            self.assertEqual(da_lista, da_mascara)

    def test_aresta_repetida_e_ignorada(self):
        g = Grafo(3, [(0, 1), (1, 0), (0, 1)])
        self.assertEqual(g.m, 1)

    def test_laco_e_fora_do_intervalo(self):
        with self.assertRaises(ValueError):
            Grafo(3, [(1, 1)])
        with self.assertRaises(ValueError):
            Grafo(3, [(0, 3)])


class TestComplemento(unittest.TestCase):
    def test_numero_de_arestas(self):
        g = Grafo.de_arquivo(EXEMPLO)
        self.assertEqual(complemento(g).m, 28 - 11)

    def test_involucao(self):
        g = Grafo.de_arquivo(EXEMPLO)
        self.assertEqual(complemento(complemento(g)).arestas(), g.arestas())

    def test_lista_igual_matriz(self):
        g = Grafo.de_arquivo(EXEMPLO)
        self.assertEqual(complemento_por_lista(g).arestas(),
                         complemento(g).arestas())

    def test_casos_limite(self):
        sem = Grafo.de_arquivo(os.path.join(LIMITE, "sem_arestas.txt"))
        self.assertEqual(complemento(sem).m, 10)    # vira K5
        k5 = Grafo.de_arquivo(os.path.join(LIMITE, "completo_k5.txt"))
        self.assertEqual(complemento(k5).m, 0)


if __name__ == "__main__":
    unittest.main()