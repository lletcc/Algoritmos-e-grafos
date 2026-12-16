# Algoritmos-e-grafos

IC0004 – Trabalho prático: Interferência na Rede Sem Fio do Campus (Python 3.10+, sem dependências).

**Equipe:** Arthur, Gisele e Leticia

Resolvedor exato de **Conjunto Independente Máximo** (força bruta e backtracking com poda).
**Cobertura de Vértices** e **Clique** são resolvidas apenas por redução a ele.

## Uso

```
python main.py <arquivo> <ci|cv|clique>
python main.py instancias/predio_exemplo.txt cv
```

Saída: tabela `campo / forca-bruta / backtracking` (tamanho, vertices, valido,
nos_explorados, tempo_ms). Limite de 60 s por método (`excedido` ao estourar);
`LIMITE_S=5 python main.py ...` altera o limite só para experimentos.

## Testes

```
python -m unittest discover -s tests -t .
```

## Organização

| Arquivo | Tarefa |
|---|---|
| `src/grafo.py` | 5.1 grafo (matriz, lista, máscaras de bits), leitura, complemento |
| `src/verificadores.py` | 5.2 `eh_independente`, `eh_cobertura`, `eh_clique` |
| `src/solver.py` | 5.3 força bruta e backtracking (reduções de grau 0/1, poda por cobertura em cliques, ramificação no vértice de maior grau) |
| `src/reducoes.py` | 5.4 `cobertura_minima`, `clique_maxima` (chamam o resolvedor de CI) |
| `main.py` | linha de comando |
| `tests/` | testes unitários; `instancias/publicas/` traz as instâncias e o gabarito |
| `scripts/rodar.py` | roda `main.py` nas instâncias e confere com o gabarito (gera `resultados/*.json`) |
| `scripts/gerar_relatorio.py` | monta `relatorio/relatorio.tex` (tabela) a partir de `resultados/` |
| `relatorio/` | relatório (`relatorio.pdf`, fonte em LaTeX) |
