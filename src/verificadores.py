"""Tarefa 5.2 - Verificadores (tempo polinomial)."""


def _bem_formado(g, conjunto):
    """True se os vertices estao no intervalo [0, n) e sem repeticao. O(k)."""
    vistos = set()
    for v in conjunto:
        if not (0 <= v < g.n) or v in vistos:
            return False
        vistos.add(v)
    return True


def eh_independente(g, s):
    """Nenhum par de s e aresta. O(k^2) consultas O(1) a matriz."""
    s = list(s)
    if not _bem_formado(g, s):
        return False
    return not any(g.matriz[s[i]][s[j]]
                   for i in range(len(s)) for j in range(i + 1, len(s)))


def eh_cobertura(g, c):
    """Toda aresta tem extremidade em c. O(n + m)."""
    c = list(c)
    if not _bem_formado(g, c):
        return False
    dentro = set(c)
    return all(u in dentro or v in dentro for u, v in g.arestas())


def eh_clique(g, k):
    """Todo par de k e aresta. O(k^2)."""
    k = list(k)
    if not _bem_formado(g, k):
        return False
    return all(g.matriz[k[i]][k[j]]
               for i in range(len(k)) for j in range(i + 1, len(k)))
