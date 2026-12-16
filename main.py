"""IC0004 - Trabalho pratico. Uso: python main.py <arquivo> <ci|cv|clique>

Cada metodo (forca bruta, backtracking) tem limite de 60 s. A variavel de
ambiente LIMITE_S altera esse limite (somente para experimentos).
"""
import os
import sys
import time

from src.grafo import Grafo
from src.reducoes import clique_maxima, cobertura_minima
from src.solver import ci_backtracking, ci_forca_bruta
from src.verificadores import eh_clique, eh_cobertura, eh_independente

CHECAGEM = {"ci": eh_independente, "cv": eh_cobertura, "clique": eh_clique}


def executar(g, problema, resolvedor, limite):
    t0 = time.perf_counter()
    prazo = t0 + limite
    if problema == "ci":
        r = resolvedor(g, prazo)
    elif problema == "cv":
        r = cobertura_minima(g, resolvedor, prazo)
    else:
        r = clique_maxima(g, resolvedor, prazo)
    ms = (time.perf_counter() - t0) * 1000
    if r.excedido:
        return ["-", "-", "-", "-", "excedido"]
    valido = "sim" if CHECAGEM[problema](g, r.vertices) else "nao"
    lista = ",".join(map(str, r.vertices)) or "-"
    return [str(len(r.vertices)), lista, valido, str(r.nos), f"{ms:.3f}"]


def main():
    if len(sys.argv) != 3 or sys.argv[2] not in CHECAGEM:
        print("uso: python main.py <arquivo> <ci|cv|clique>", file=sys.stderr)
        return 1
    try:
        g = Grafo.de_arquivo(sys.argv[1])
    except (OSError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    limite = float(os.environ.get("LIMITE_S", "60"))
    fb = executar(g, sys.argv[2], ci_forca_bruta, limite)
    bt = executar(g, sys.argv[2], ci_backtracking, limite)
    rotulos = ["tamanho", "vertices", "valido", "nos_explorados", "tempo_ms"]
    print(f"{'campo':<16} {'forca-bruta':<14} backtracking")
    for rot, a, b in zip(rotulos, fb, bt):
        print(f"{rot:<16} {a:<14} {b}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
