# Copia as peças da V2 para assets/, reduzidas para o tamanho do vídeo.
from PIL import Image
I = '../../estrutura/img/'
itens = {'A_por_do_sol': 1400, 'A_verde': 1000, 'B_selo': 1000, 'D_umacor': 1000, 'C_horizontal': 1800, 'E_icones': 700,
  'A_viva': 1300, 'A_amarela': 1300, 'A_amarela_fundo_verde': 1300, 'B_viva': 1300, 'B_amarela': 1300, 'B_amarela_anel_vermelho': 1300,
  'A_florido_sol': 1100, 'B_florido_selo': 1100, 'A_briefing': 1100, 'B_selo_briefing': 1100, 'C_sem_mascote': 1100,
  'D_tipografica': 1600, 'F_padrao_tropical': 2400, 'fachada_F1b': 1920,
  '3d_f1b_frente_dia': 2200, '3d_f1b_diagonal_tarde': 2200, '3d_f1b_frente_noite': 2200}
for n, m in itens.items():
    ext = 'png' if n.startswith('3d') is False and n.endswith(('dia','tarde','noite')) is False else 'jpg'
    im = Image.open(I + n + ('.jpg' if n.startswith(('3d', 'fachada')) else '.png')).convert('RGB'); im.thumbnail((m, m), Image.LANCZOS)
    im.save(f'../assets/{n}.jpg', quality=92); print(n, im.size)
for n, src, m in (('mascote_camisa', I + 'mascote_camisa.png', 1100), ('tatu_cor', '../../logo/tatu_cor.png', 2000)):
    im = Image.open(src); im.thumbnail((m, m), Image.LANCZOS); im.save(f'../assets/{n}.png'); print(n, im.size)
