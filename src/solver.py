"""Tarefa 5.3 - Resolvedor exato de Conjunto Independente Maximo.

Dois metodos: forca bruta e backtracking com poda. Ambos devolvem um
Resultado; se o prazo estourar, `excedido` e True.
"""
import time
from dataclasses import dataclass, field


@dataclass
class Resultado:
    vertices: list = field(default_factory=list)  # ordem crescente
    nos: int = 0                                  # subconjuntos (FB) / chamadas (BT)
    excedido: bool = False


def _bits(mask):
    """Vertices (crescente) de uma mascara."""
    out = []
    while mask:
        b = mask & -mask
        out.append(b.bit_length() - 1)
        mask ^= b
    return out


# ----------------------------- Forca bruta -----------------------------
def ci_forca_bruta(g, prazo):
    """Enumera os 2^n subconjuntos e guarda o maior independente."""
    r = Resultado()
    adj = g.adj_mask
    melhor, melhor_s = -1, 0
    total = 1 << g.n
    agora = time.perf_counter
    for s in range(total):
        r.nos += 1
        if (s & 0x3FFF) == 0 and agora() > prazo:
            r.excedido = True
            return r
        pc = s.bit_count()
        if pc <= melhor:          # nao pode melhorar: dispensa o teste
            continue
        t, ok = s, True
        while t:
            b = t & -t
            if adj[b.bit_length() - 1] & s:
                ok = False
                break
            t ^= b
        if ok:
            melhor, melhor_s = pc, s
    r.vertices = _bits(melhor_s)
    return r


# ----------------------------- Backtracking ----------------------------
class _Abort(Exception):
    pass


def ci_backtracking(g, prazo):
    """Backtracking com poda.

    Em cada chamada:
      1. reducoes exatas: vertice de grau 0 ou 1 (no subgrafo disponivel)
         entra na solucao (no grau 1 remove-se tambem o vizinho);
      2. poda: |parcial| + L <= |melhor| descarta o ramo, com L = numero de
         cliques de uma particao gulosa dos disponiveis (um independente
         pega no maximo 1 vertice por clique), L <= |disponiveis|;
      3. ramificacao no vertice de maior grau: (i) v entra (remove N[v]);
         (ii) v nao entra (remove v).
    """
    adj = g.adj_mask
    r = Resultado()
    estado = {"nos": 0, "melhor": [], "tam": 0}
    atual = []
    agora = time.perf_counter

    def cobertura_cliques(av):
        rem, cnt = av, 0
        while rem:
            b = rem & -rem
            v = b.bit_length() - 1
            rem ^= b
            cnt += 1
            cand = rem & adj[v]
            while cand:
                c = cand & -cand
                u = c.bit_length() - 1
                rem ^= c
                cand &= adj[u]
        return cnt

    def rec(av):
        estado["nos"] += 1
        if (estado["nos"] & 255) == 0 and agora() > prazo:
            raise _Abort
        marca = len(atual)
        mudou = True
        while mudou:                                   # 1. reducoes
            mudou = False
            t = av
            while t:
                b = t & -t
                t ^= b
                if not av & b:
                    continue
                v = b.bit_length() - 1
                viz = adj[v] & av
                if viz == 0:
                    atual.append(v)
                    av ^= b
                    mudou = True
                elif viz & (viz - 1) == 0:             # grau 1
                    atual.append(v)
                    av ^= b | viz
                    mudou = True
        if av == 0:
            if len(atual) > estado["tam"]:
                estado["tam"], estado["melhor"] = len(atual), atual[:]
            del atual[marca:]
            return
        lim = min(av.bit_count(), cobertura_cliques(av))   # 2. poda
        if len(atual) + lim <= estado["tam"]:
            del atual[marca:]
            return
        v, dmax, t = -1, -1, av                        # 3. ramificacao
        while t:
            b = t & -t
            t ^= b
            x = b.bit_length() - 1
            d = (adj[x] & av).bit_count()
            if d > dmax:
                dmax, v = d, x
        atual.append(v)
        rec(av & ~adj[v] & ~(1 << v))                  # v entra
        atual.pop()
        rec(av & ~(1 << v))                            # v nao entra
        del atual[marca:]

    try:
        rec((1 << g.n) - 1)
    except _Abort:
        r.excedido = True
    r.nos = estado["nos"]
    if not r.excedido:
        r.vertices = sorted(estado["melhor"])
    return r
