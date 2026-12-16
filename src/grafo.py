"""Tarefa 5.1 - Representacao do grafo e complemento.

Vertices numerados de 0 a n-1. O grafo mantem tres representacoes:
  * matriz de adjacencia (matriz[u][v] -> bool)
  * lista de adjacencia  (adj[u] -> lista de vizinhos)
  * mascaras de bits     (adj_mask[u] -> int; bit v ligado se {u,v} esta em E)
As mascaras nao sao exigidas mas podem servir para acelerar o
backtracking mais adiante.
"""


class Grafo:
    def __init__(self, n, arestas=()):
        self.n = n
        self.m = 0
        self.matriz = [[False] * n for _ in range(n)]
        self.adj = [[] for _ in range(n)]
        self.adj_mask = [0] * n
        for u, v in arestas:
            self.adicionar_aresta(u, v)

    def adicionar_aresta(self, u, v):
        if not (0 <= u < self.n and 0 <= v < self.n):
            raise ValueError(f"aresta ({u}, {v}) fora do intervalo")
        if u == v:
            raise ValueError(f"laco em {u} nao permitido")
        if self.matriz[u][v]:          # aresta repetida: ignora
            return
        self.matriz[u][v] = True
        self.matriz[v][u] = True
        self.adj[u].append(v)
        self.adj[v].append(u)
        self.adj_mask[u] |= 1 << v
        self.adj_mask[v] |= 1 << u
        self.m += 1

    def tem_aresta(self, u, v):
        return self.matriz[u][v]

    def grau(self, v):
        return len(self.adj[v])

    def arestas(self):
        """Lista de arestas (u, v) com u < v, em ordem."""
        return [(u, v) for u in range(self.n)
                for v in sorted(self.adj[u]) if v > u]

    @classmethod
    def de_arquivo(cls, caminho):
        """Le o formato do enunciado, ignorando linhas vazias e '#'."""
        linhas = []
        with open(caminho, encoding="utf-8") as f:
            for bruta in f:
                linha = bruta.strip()
                if linha and not linha.startswith("#"):
                    linhas.append(linha)

        if not linhas:
            raise ValueError(f"{caminho}: arquivo sem cabecalho 'n m'")

        n, m = map(int, linhas[0].split())
        corpo = linhas[1:]
        if len(corpo) != m:
            raise ValueError(
                f"{caminho}: cabecalho diz {m} arestas, mas ha {len(corpo)}")

        g = cls(n)
        for linha in corpo:
            u, v = map(int, linha.split())
            g.adicionar_aresta(u, v)
        return g

    def __repr__(self):
        return f"Grafo(n={self.n}, m={self.m})"


def complemento(g):
    """Complemento via MATRIZ: percorre cada par u < v uma vez """
    h = Grafo(g.n)
    for u in range(g.n):
        for v in range(u + 1, g.n):
            if not g.matriz[u][v]:
                h.adicionar_aresta(u, v)
    return h


def complemento_por_lista(g):
    h = Grafo(g.n)
    for u in range(g.n):
        marcado = [False] * g.n
        for v in g.adj[u]:
            marcado[v] = True
        for v in range(u + 1, g.n):
            if not marcado[v]:
                h.adicionar_aresta(u, v)
    return h