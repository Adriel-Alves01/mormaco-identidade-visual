"""Exporta camadas vetoriais (paths SVG) para SVG, PDF, EPS e AI (PDF compatível)."""
import re, shutil, pymupdf as fitz

def paths(svgfile):
    return re.findall(r'<path d="([^"]+)"', open(svgfile, encoding='utf-8').read())

def _tok(d):
    for m in re.finditer(r'[MmLlHhVvCcSsQqZz]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?', d):
        yield m.group()

def _ps(d, H, tf=None):
    a_, b_, c_, d_, e_, f_ = tf or (1, 0, 0, 1, 0, 0)
    T = lambda u, v: (a_*u + c_*v + e_, H - (b_*u + d_*v + f_))
    t = list(_tok(d)); i = 0; out = []; x = y = sx = sy = 0; cmd = None; lc = None
    num = lambda: float(t[i])
    while i < len(t):
        if t[i].isalpha(): cmd = t[i]; i += 1
        if cmd in 'Zz': out.append('closepath'); x, y = sx, sy; continue
        r = cmd.islower(); C = cmd.upper()
        def P(k): return float(t[i + k])
        if C == 'M':
            nx, ny = P(0) + (x if r else 0), P(1) + (y if r else 0); i += 2
            out.append('%.2f %.2f moveto' % T(nx, ny)); x, y = sx, sy = nx, ny; cmd = 'l' if r else 'L'
        elif C == 'L':
            x, y = P(0) + (x if r else 0), P(1) + (y if r else 0); i += 2; out.append('%.2f %.2f lineto' % T(x, y))
        elif C == 'H':
            x = P(0) + (x if r else 0); i += 1; out.append('%.2f %.2f lineto' % T(x, y))
        elif C == 'V':
            y = P(0) + (y if r else 0); i += 1; out.append('%.2f %.2f lineto' % T(x, y))
        elif C == 'C':
            ox, oy = (x, y) if r else (0, 0)
            a = [P(k) for k in range(6)]; i += 6
            p = [(a[0]+ox, a[1]+oy), (a[2]+ox, a[3]+oy), (a[4]+ox, a[5]+oy)]
            out.append(' '.join('%.2f %.2f' % T(u, v) for u, v in p) + ' curveto'); x, y = p[2]
        else:
            raise ValueError('comando não suportado: ' + cmd)
    return '\n'.join(out)

def svg(out, layers, W, H, bg=None):
    def g(L):
        ds, c = L[0], L[1]; tf = L[2] if len(L) > 2 else None
        t = f' transform="matrix({",".join(f"{v:.4f}" for v in tf)})"' if tf else ''
        return f'<g fill="{c}"{t}>' + ''.join(f'<path d="{d}"/>' for d in ds) + '</g>'
    body = ''.join(g(L) for L in layers)
    open(out, 'w', encoding='utf-8').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{f'<rect width="{W}" height="{H}" fill="{bg}"/>' if bg else ''}{body}</svg>')

def eps(out, layers, W, H, title='Mormaco'):
    hx = lambda c: [int(c[k:k+2], 16) / 255 for k in (1, 3, 5)]
    s = [f'%!PS-Adobe-3.0 EPSF-3.0\n%%BoundingBox: 0 0 {round(W)} {round(H)}\n%%HiResBoundingBox: 0 0 {W} {H}\n%%Title: {title}\n%%Creator: Adriel Design\n%%EndComments', f'0 0 {W} {H} rectclip']
    for L in layers:
        ds, c = L[0], L[1]; tf = L[2] if len(L) > 2 else None
        r, g, b = hx(c); s.append(f'{r:.4f} {g:.4f} {b:.4f} setrgbcolor')
        s.append('newpath\n' + '\n'.join(_ps(d, H, tf) for d in ds) + '\nfill')
    s.append('showpage\n%%EOF\n'); open(out, 'w').write('\n'.join(s))

def todos(base, layers, W, H, bg=None):
    """base sem extensão -> .svg .pdf .eps .ai"""
    if bg: layers = [([f"M0,0L{W},0L{W},{H}L0,{H}Z"], bg)] + list(layers)
    svg(base + '.svg', layers, W, H)
    doc = fitz.open(base + '.svg'); pdf = fitz.open('pdf', doc.convert_to_pdf()); pdf.set_metadata({'title': base.split('/')[-1], 'author': 'Adriel Design'})
    pdf.save(base + '.pdf', deflate=True); shutil.copy(base + '.pdf', base + '.ai')
    eps(base + '.eps', layers, W, H, base.split('/')[-1])
