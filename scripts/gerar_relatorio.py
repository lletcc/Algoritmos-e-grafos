"""Gera relatorio/relatorio.tex a partir dos resultados/*.json (execute na raiz do repo)."""
import glob, json

with open('instancias/publicas/gabarito_publico.json') as fh:
    gab = json.load(fh)
R = {}
for f in ['resultados/pequenas.json', 'resultados/grandes_cv_clique.json'] + sorted(glob.glob('resultados/grandes_ci_*.json')):
    with open(f) as fh:
        for x in json.load(fh):
            R.setdefault(x['arq'], {})[x['prob']] = x

def fmt(t):
    if t == 'excedido': return 'exc.'
    v = float(t)
    return f'{v:.3f}' if v < 10 else (f'{v:.1f}' if v < 1000 else f'{v:.0f}')

rows = []
for f in sorted(gab, key=lambda s: (gab[s]['n'], gab[s]['p'])):
    if f not in R: continue
    g, d = gab[f], R[f]
    ci, cl = d.get('ci'), d['clique']
    fb_ci = fmt(ci['tempo_ms'][0]) if ci else 'exc.'
    bt_n = (ci or d['cv'])['nos_explorados'][1]
    bt_t = fmt((ci or d['cv'])['tempo_ms'][1])
    rows.append(f"{g['n']} & {g['p']} & {g['m']} & {g['ci']} & {g['cv']} & {g['clique']} & {fb_ci} & "
                f"{fmt(cl['tempo_ms'][0])} & {bt_n} & {cl['nos_explorados'][1]} & {bt_t} & {fmt(cl['tempo_ms'][1])} \\\\")
with open('relatorio/relatorio_template.tex') as fh:
    tex = fh.read().replace('%%TABELA%%', '\n'.join(rows))
with open('relatorio/relatorio.tex', 'w') as fh:
    fh.write(tex)
