"""Pastas 04 LOGO, 05 ÍCONE E SELO e 10 EDITÁVEIS a partir dos HTML da V2 (cores de cores.json).
python entrega_logos.py"""
import os, re, shutil, subprocess, tempfile, base64
from pathlib import Path
import pymupdf
from PIL import Image
from marca import C, FONTES, R
from logos import SRC, CH, recolor

LOGO, ICO, EDT = (os.path.join(R, p) for p in ('04 LOGO', '05 ÍCONE E SELO', '10 EDITÁVEIS'))
CR = C['creme']


def html(nome, s=None):
    """HTML recolorido sem fundo, salvo dentro de SRC (para achar as imagens do tatu)."""
    s = s or open(os.path.join(SRC, nome + '.html'), encoding='utf-8').read()
    s = re.sub(r'<link href="https://fonts[^>]+>', '', s).replace('<style>', '<style>' + FONTES, 1)
    s = s.replace('body{margin:0;background:#cfc8bb}', 'body{margin:0;background:transparent}')
    s = re.sub(r'<rect width="\d+" height="\d+" fill="#F6EFE3"/>', '', s, count=1)
    s = re.sub(r'(<div style=")background:#F6EFE3;', r'\1', s)
    p = os.path.join(SRC, f'_ent_{nome}.html'); open(p, 'w', encoding='utf-8').write(recolor(s)); return p


def chrome(p, *args):
    d = tempfile.mkdtemp()
    subprocess.run([CH, '--headless=new', '--disable-gpu', '--user-data-dir=' + d, '--hide-scrollbars', '--no-pdf-header-footer',
                    '--default-background-color=00000000', '--virtual-time-budget=8000', *args, Path(p).as_uri()], capture_output=True)


def pdf_recortado(src_pdf, out_pdf, bbox_px, W):
    """Corta a página do PDF no retângulo útil (bbox do PNG em px da página)."""
    doc = pymupdf.open(src_pdf); pg = doc[0]; k = pg.rect.width / W
    pg.set_cropbox(pymupdf.Rect(*(v * k for v in bbox_px)) & pg.mediabox); doc.save(out_pdf); doc.close()


def exportar(nome, pasta, base, escala=4):
    os.makedirs(pasta, exist_ok=True); p = html(nome)
    W, H = map(int, re.search(r'size:(\d+)px (\d+)px', open(p, encoding='utf-8').read()).groups())
    png = os.path.join(pasta, base + '.png'); t = tempfile.mkdtemp(); tmp_pdf = os.path.join(t, 'a.pdf')
    chrome(p, f'--force-device-scale-factor={escala}', f'--window-size={W},{H}', '--screenshot=' + os.path.join(t, 'a.png')); shutil.move(os.path.join(t, 'a.png'), png)
    chrome(p, '--print-to-pdf=' + tmp_pdf); os.remove(p)
    im = Image.open(png); bb = im.getbbox(); im.crop(bb).save(png)
    pdf = os.path.join(pasta, base + '.pdf'); pdf_recortado(tmp_pdf, pdf, [v / escala for v in bb], W)
    shutil.copy(pdf, os.path.join(pasta, base + '.ai'))
    doc = pymupdf.open(pdf); open(os.path.join(pasta, base + '.svg'), 'w', encoding='utf-8').write(doc[0].get_svg_image(text_as_path=True)); doc.close()
    jpg(png, os.path.join(pasta, base + '-fundo-creme.jpg'))
    return png


def jpg(png, out, fundo=CR, margem=.08):
    im = Image.open(png).convert('RGBA'); m = int(max(im.size) * margem)
    bg = Image.new('RGB', (im.width + 2 * m, im.height + 2 * m), fundo); bg.paste(im, (m, m), im); bg.save(out, quality=92)


def tingir(png, out, cor):
    im = Image.open(png).convert('RGBA'); a = im.getchannel('A')
    Image.merge('RGBA', (*Image.new('RGB', im.size, cor).split(), a)).save(out)


def logos():
    if os.path.isdir(LOGO): shutil.rmtree(LOGO)
    exportar('A_por_do_sol', os.path.join(LOGO, '1 Principal'), 'mormaco-logo-principal')
    exportar('B_selo', os.path.join(LOGO, '2 Selo'), 'mormaco-selo')
    exportar('C_horizontal', os.path.join(LOGO, '3 Horizontal'), 'mormaco-logo-horizontal')
    um = exportar('D_umacor', os.path.join(LOGO, '4 Uma cor'), 'mormaco-logo-uma-cor-tinta')
    cr = os.path.join(LOGO, '4 Uma cor', 'mormaco-logo-uma-cor-creme.png'); tingir(um, cr, CR)
    jpg(cr, cr.replace('.png', '-fundo-tinta.jpg'), C['tinta'])
    exportar('A_principal', os.path.join(LOGO, '5 Variações'), 'mormaco-logo-fundo-verde')
    exportar('A_camisa', os.path.join(LOGO, '5 Variações'), 'mormaco-logo-tatu-camisa-florida')


ICONES = '''<!doctype html><html><head><meta charset="utf-8"><style>@page{{size:{w}px {w}px;margin:0}}
html,body{{margin:0;width:{w}px;height:{w}px;overflow:hidden;background:transparent}}</style></head><body>{svg}</body></html>'''
TATU = '''<svg viewBox="0 0 500 500" width="{w}" height="{w}"><defs><clipPath id="d2"><circle cx="250" cy="250" r="216"/></clipPath></defs>
<circle cx="250" cy="250" r="220" fill="#1E7F4A" stroke="#1E1914" stroke-width="8"/>
<image href="c_busto.png" x="30" y="60" width="480" height="412" clip-path="url(#d2)"/></svg>'''
CEDILHA = '''<svg viewBox="0 0 100 100" width="{w}" height="{w}"><rect x="3" y="3" width="94" height="94" rx="18" fill="#C8402A" stroke="#1E1914" stroke-width="4"/>
<text x="50" y="74" text-anchor="middle" font-family="Alfa Slab One" font-size="70" fill="#F6EFE3">Ç</text></svg>'''


def icones():
    if os.path.isdir(ICO): shutil.rmtree(ICO)
    os.makedirs(ICO)
    for nome, svg in (('mormaco-icone-tatu', TATU), ('mormaco-icone-c', CEDILHA)):
        W = 500
        p = html('_ic', ICONES.format(w=W, svg=svg.format(w=W)))
        png = os.path.join(ICO, nome + '.png'); pdf = os.path.join(ICO, nome + '.pdf')
        t = tempfile.mkdtemp()
        chrome(p, '--force-device-scale-factor=2.048', f'--window-size={W},{W}', '--screenshot=' + t + '/a.png')
        chrome(p, '--print-to-pdf=' + t + '/a.pdf'); os.remove(p); shutil.move(t + '/a.png', png); shutil.move(t + '/a.pdf', pdf)
        doc = pymupdf.open(pdf); open(pdf[:-4] + '.svg', 'w', encoding='utf-8').write(doc[0].get_svg_image(text_as_path=True)); doc.close()
        im = Image.open(png).convert('RGBA')
        for s in (512, 180, 32):
            im.resize((s, s), Image.LANCZOS).save(os.path.join(ICO, f'{nome}-{s}px.png'))
    c = Image.open(os.path.join(ICO, 'mormaco-icone-c.png')).convert('RGBA')
    c.save(os.path.join(ICO, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    sel = os.path.join(LOGO, '2 Selo')
    for f in os.listdir(sel): shutil.copy(os.path.join(sel, f), ICO)
    tingir(os.path.join(ICO, 'mormaco-selo.png'), os.path.join(ICO, 'mormaco-selo-carimbo-tinta.png'), C['tinta'])
    tingir(os.path.join(ICO, 'mormaco-selo.png'), os.path.join(ICO, 'mormaco-selo-carimbo-creme.png'), CR)


def _svg_editavel(nome):
    """SVG com texto vivo (fontes da pasta 07) e imagens embutidas."""
    s = open(html(nome), encoding='utf-8').read(); os.remove(os.path.join(SRC, f'_ent_{nome}.html'))
    svg = re.search(r'<svg.*</svg>', s, re.S).group(0)
    def emb(m):
        f = os.path.join(SRC, m.group(2))
        return f'{m.group(1)}="data:image/png;base64,{base64.b64encode(open(f, "rb").read()).decode()}"' if os.path.exists(f) else m.group(0)
    svg = re.sub(r'(xlink:href|href)="([^"#:]+\.png)"', emb, svg)
    svg = re.sub(r'<rect width="\d+" height="\d+" fill="#F6EFE3"/>', '', svg, count=1)
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + svg


def editaveis():
    if os.path.isdir(EDT): shutil.rmtree(EDT)
    os.makedirs(EDT)
    for nome, base in (('A_por_do_sol', 'mormaco-logo-principal'), ('B_selo', 'mormaco-selo'), ('C_horizontal', 'mormaco-logo-horizontal'),
                       ('D_umacor', 'mormaco-logo-uma-cor'), ('A_principal', 'mormaco-logo-fundo-verde'), ('A_camisa', 'mormaco-logo-tatu-camisa-florida')):
        open(os.path.join(EDT, base + '-texto-editavel.svg'), 'w', encoding='utf-8').write(_svg_editavel(nome))
    for f in ('tatu_cor.png', 'tatu_halo.png', 'tatu_1cor.png', 'c_busto.png'):
        if os.path.exists(os.path.join(SRC, f)): shutil.copy(os.path.join(SRC, f), os.path.join(EDT, 'camada-' + f.replace('_', '-')))
    open(os.path.join(EDT, 'LEIA-ME EDITÁVEIS.txt'), 'w', encoding='utf-8').write(
        'Arquivos abertos da marca Mormaço.\n\n'
        '- *-texto-editavel.svg: a logo com o texto vivo, as formas em vetor e o tatu como imagem embutida. '
        'Abre no Illustrator, Figma, Inkscape e Corel. Antes de abrir, instalem as fontes da pasta 07 '
        '(Alfa Slab One e Oswald), senão o texto aparece em outra letra.\n'
        '- camada-*.png: o tatu separado, com fundo transparente, para montar peças novas.\n'
        '- Para impressão e fachada usem os PDF, AI e SVG da pasta 04: lá o texto já está convertido em curva.\n\n'
        'Cores (HEX):\n' + '\n'.join(f'  {k}: {C[k]}' for k in ('tomate', 'manga', 'bandeira', 'creme', 'tinta')) +
        f'\n  pôr do sol (degradê): {" → ".join(C["poente"])}\n')


if __name__ == '__main__':
    logos(); print('04 ok'); icones(); print('05 ok'); editaveis(); print('10 ok')
