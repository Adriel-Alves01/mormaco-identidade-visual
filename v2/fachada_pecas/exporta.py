# Exporta cada faixa sozinha (3200×300 px) para o PDF, e a F1b sem fundo para o 3D.
import os
os.makedirs('png',exist_ok=True)
def salva(lista,js,pre):
    for t,d,svg in lista:
        n=pre+t.split(' ·')[0]
        svg=svg.replace('width="1520" height="142.5"','width="1600" height="150"')
        open(f'png/{n}.html','w',encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet"><style>html,body{{margin:0;background:transparent;overflow:hidden}}svg{{display:block}}</style></head><body>{svg}{js}</body></html>')
g={}; exec(open('pecas.py',encoding='utf-8').read(),g); salva(g['F'],g['js'],'')
g={}; exec(open('faixas3.py',encoding='utf-8').read(),g); salva(g['F'],g['js'],'')
# F1b só com as letras (fundo transparente), para aplicar sobre o ACM do 3D
svg=f'<svg viewBox="0 0 1600 150" width="1600" height="150">{g["DEFS"]}{g["nm"](g["CR"],g["TI"])}{g["sub"](g["CR"],g["MA"])}</svg>'
open('png/F1b_letras.html','w',encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Oswald:wght@500;600&display=block" rel="stylesheet"><style>html,body{{margin:0;background:transparent;overflow:hidden}}svg{{display:block}}</style></head><body>{svg}</body></html>')
