"""Tarefa 5.4 - Reducoes. CV e Clique NAO tem resolvedor proprio:
ambos chamam o resolvedor de Conjunto Independente recebido como parametro."""
from src.grafo import complemento


def cobertura_minima(g, resolvedor_ci, prazo):
    """S independente em G  <=>  V \\ S cobertura de G. Custo extra O(n)."""
    r = resolvedor_ci(g, prazo)
    if not r.excedido:
        dentro = set(r.vertices)
        r.vertices = [v for v in range(g.n) if v not in dentro]
    return r


def clique_maxima(g, resolvedor_ci, prazo):
    """K clique em G  <=>  K independente no complemento de G.
    Custo extra: construir o complemento, Theta(n^2)."""
    return resolvedor_ci(complemento(g), prazo)
