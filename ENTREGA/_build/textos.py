"""Textos do LEIA-ME e do Manual. Tom: direto, primeira pessoa, falando com 'vocês'."""

ASSINATURA = 'Adriel · Design e desenvolvimento web'

# ---------------------------------------------------------------- LEIA-ME
LEIA_ME_INTRO = (
    'Esta pasta tem tudo o que é da marca do Mormaço. Cada pasta tem um número e cada arquivo '
    'tem um nome que diz o que ele é. Quando alguém pedir a logo, vocês encontram em dois cliques.')

PASTAS = [
    ('01', 'LEIA-ME', 'Este guia.'),
    ('02', 'MANUAL DA MARCA', 'As regras de uso: versões da logo, tamanho mínimo, cores, fontes e o que evitar. Mandem para quem for produzir qualquer peça.'),
    ('03', 'APRESENTAÇÃO', 'A ideia por trás do nome, do tatu e das cores. Boa para mostrar a sócios e parceiros.'),
    ('04', 'LOGO', 'A logo principal, o selo, a horizontal, as versões de uma cor e as variações aprovadas.'),
    ('05', 'ÍCONE E SELO', 'Versões pequenas: foto de perfil, favicon do site, adesivo, carimbo.'),
    ('06', 'MASCOTE', 'O tatu sozinho. A pintura em PNG e o traço em vetor para bordado, carimbo e gravação.'),
    ('07', 'FONTES E ESPECIFICAÇÕES', 'Tudo o que é técnico: fontes para instalar, códigos das cores, tamanhos de letra, medidas de arquivo, regras de impressão e um arquivo pronto para o programador do site.'),
    ('08', 'GRAFISMOS E ESTAMPA', 'Coqueiro, folha, sol e copo, e a estampa da marca em quatro cores.'),
    ('09', 'MOCKUPS', 'A marca aplicada em camisetas, aventais, capas de cardápio, copos e Instagram.'),
    ('10', 'EDITÁVEIS', 'Arquivos abertos para quem for mexer na arte: gráfica, designer ou programador do site.'),
    ('11', 'REDES SOCIAIS', 'Foto de perfil, capas de destaque e os modelos de post e story para editar no Canva.'),
    ('12', 'EXTRA · SITE E SISTEMA FUTURO', 'Uma prévia do visual para quando vocês quiserem um site com sistema integrado: cardápio digital, pedidos pela mesa e gestão financeira.'),
]

QUAL_ARQUIVO = [
    ('Vai imprimir (gráfica, adesivo, cardápio, camiseta)', 'PDF. Se a gráfica pedir, mandem o EPS ou o AI.'),
    ('Vai fazer fachada, letreiro, LED ou corte', 'SVG, EPS ou AI. São vetor e não perdem qualidade em nenhum tamanho.'),
    ('Vai postar ou usar no celular', 'PNG. O fundo é transparente, então funciona sobre qualquer foto ou cor.'),
    ('Vai mandar por WhatsApp ou e-mail para alguém ver', 'JPG. É mais leve.'),
    ('Vai editar post ou story', 'Os modelos do Canva, na pasta 11.'),
]

FORMATOS = [
    ('SVG', 'vetor, abre no navegador, no Illustrator, no Figma e no Canva'),
    ('PDF', 'vetor, padrão de gráfica'),
    ('EPS', 'vetor, para gráficas e programas mais antigos'),
    ('AI', 'abre direto no Illustrator'),
    ('PNG', 'imagem com fundo transparente'),
    ('JPG', 'imagem com fundo, mais leve'),
]

FONTES_INSTALAR = (
    'Na pasta 07 estão as duas fontes da marca: Alfa Slab One e Oswald. No Windows, clique com o '
    'botão direito no arquivo e escolha Instalar. No Mac, dê dois cliques e escolha Instalar fonte. '
    'As duas são gratuitas e podem ser usadas em qualquer peça, inclusive comercial.')

CUIDADOS = [
    'Não redesenhem nem mudem as cores da logo. Se precisar de uma versão nova, falem comigo.',
    'Mandem o manual junto quando pedirem qualquer peça para gráfica ou outro profissional.',
    'Guardem uma cópia desta pasta fora do Drive também.',
]

# ---------------------------------------------------------------- MANUAL
MANUAL = {
    'apresentacao': (
        'Este manual mostra como usar a marca do Mormaço para que ela apareça sempre do mesmo jeito: '
        'na fachada, no copo, no cardápio e no Instagram. Ele vale para quem trabalha no bar e para '
        'qualquer pessoa de fora que for produzir uma peça: gráfica, designer, programador ou quem cuidar '
        'das redes. Na dúvida, sigam o que está aqui.'),
    'conceito': [
        ('O nome', 'Mormaço é aquele calor abafado do fim da tarde, quando o sol já baixou mas o dia ainda '
                   'não esfriou. É a hora que pede uma cerveja gelada e um petisco.'),
        ('O tatu', 'O tatu é bicho do chão quente brasileiro. Aqui ele está de chapéu de palha, óculos escuros '
                   'e chope na mão: o cliente que chegou cedo e não tem pressa de ir embora.'),
        ('O pôr do sol', 'O círculo atrás do tatu é o sol se pondo, com as faixas de luz do horizonte. É o '
                         'horário do Mormaço desenhado na logo.'),
        ('A placa', 'O nome vem numa placa de boteco, com letra grossa e contorno escuro. Lê bem de longe e '
                    'lembra os letreiros pintados à mão dos bares de esquina.'),
    ],
    'versoes': [
        ('Principal', 'Uso preferencial. Fachada, cardápio, materiais grandes.'),
        ('Selo', 'Peças redondas e pequenas: copo, adesivo, embalagem, carimbo.'),
        ('Horizontal', 'Espaços largos e baixos: testeira, rodapé, assinatura de e-mail.'),
        ('Tipográfica', 'Quando o tatu não cabe: letreiro estreito, etiqueta, bordado pequeno.'),
        ('Ícone', 'Foto de perfil, favicon, figurinha.'),
    ],
    'protecao': (
        'Em volta da logo existe uma área livre que nenhum texto, foto ou borda pode ocupar. A medida dessa '
        'área é X, a altura das letras de "MORMAÇO". Assim a marca respira e não se mistura com o resto da peça.'),
    'minimo': [
        ('Logo principal', '3 cm', '120 px'),
        ('Selo', '2,5 cm', '100 px'),
        ('Horizontal', '4 cm de largura', '160 px'),
        ('Ícone', '1 cm', '32 px'),
    ],
    'minimo_nota': 'Abaixo desses tamanhos o traço do tatu fecha. Usem o selo ou o ícone.',
    'erros': [
        'Esticar ou achatar',
        'Girar',
        'Trocar as cores',
        'Aplicar sombra, brilho ou contorno extra',
        'Colocar sobre foto ou fundo sem contraste',
        'Trocar a fonte do nome',
        'Tirar o tatu da placa ou mudar o tatu de lugar',
        'Usar o tatu de camisa florida no lugar da logo principal',
    ],
    'cores_nota': (
        'A paleta nasce do fim de tarde: o vermelho do sol, o amarelo da luz e do chope, o verde da bandeira '
        'e o creme do papel. O tinta faz os contornos e o texto. Usem o creme como base e as outras cores '
        'para dar destaque; o vermelho e o verde não devem dividir a mesma área em partes iguais.'),
    'tipografia': [
        ('Alfa Slab One', 'Nome e títulos', 'Letra grossa de placa. Usem em títulos curtos, sempre em caixa alta, '
                                            'nunca em textos longos.'),
        ('Oswald', 'Apoio, textos e preços', 'Condensada e fácil de ler. Funciona em subtítulos, cardápio, '
                                              'preços e textos de post. Pesos de 300 a 700.'),
    ],
    'mascote': (
        'O tatu é o personagem do Mormaço. Pode aparecer sozinho em posts, camisetas, adesivos e decoração. '
        'Usem sempre o desenho original, sem redesenhar, cortar a cabeça ou mudar as cores. A pintura colorida é '
        'a versão principal; o traço de uma cor serve para bordado, carimbo, gravação a laser e silk.'),
    'grafismos': (
        'Coqueiro, folha, sol e copo usam o mesmo traço de xilogravura do tatu. Servem de apoio em cardápio, '
        'posts, embalagens e parede. A estampa é contínua: pode ser repetida em qualquer tamanho sem emenda aparente.'),
    'redes': [
        ('Tom de voz', 'Descontraído e direto, como garçom conhecido. Frases curtas, sem exagero de emoji.'),
        ('Fotos', 'Luz quente, de fim de tarde. Petiscos e chope de perto. Evitem filtros frios.'),
        ('Modelos', 'Usem os modelos do Canva. Troquem texto e foto, mantenham fontes, cores e posições.'),
    ],
}
