"""Roda main.py nas instancias publicas e confere com o gabarito.
uso: python scripts/rodar.py <limite_s> <nmin> <nmax> <problemas,> <saida.json> [shard/total]"""
import json, os, subprocess, sys

lim, nmin, nmax, probs, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4].split(','), sys.argv[5]
shard, total = map(int, sys.argv[6].split('/')) if len(sys.argv) > 6 else (0, 1)
pub = 'instancias/publicas'
with open(f'{pub}/gabarito_publico.json') as fh:
    gab = json.load(fh)
env = dict(os.environ, LIMITE_S=lim)
fs = [f for f in sorted(gab, key=lambda s: (gab[s]['n'], gab[s]['p'])) if nmin <= gab[f]['n'] <= nmax][shard::total]
res, bad = [], 0
for f in fs:
    for prob in probs:
        o = subprocess.run([sys.executable, 'main.py', f'{pub}/{f}', prob], capture_output=True, text=True, env=env).stdout.split('\n')
        d = {l.split()[0]: l.split()[1:] for l in o[1:] if l}
        for k in (0, 1):
            if d['tamanho'][k] != '-' and int(d['tamanho'][k]) != gab[f][prob]:
                bad += 1; print('ERRO', f, prob)
            if d['valido'][k] not in ('-', 'sim'):
                bad += 1; print('INVALIDO', f, prob)
        res.append(dict(arq=f, prob=prob, lim=lim, **d))
with open(out, 'w') as fh:
    json.dump(res, fh)
print('ok', len(res), 'divergencias', bad)
