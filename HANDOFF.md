# MORMAÇO – Bar e Petiscaria · HANDOFF para o próximo Claude

> Leia isto INTEIRO antes de fazer qualquer coisa. Você é a continuação do mesmo trabalho.
> O usuário é o **Adriel** (designer). O cliente final é o **Gabriel** (dono do bar Mormaço).
> Responda sempre em **português**, com tom humano e direto.
> Data da passagem: **2026-12-09**.

---

## 1. Regras que o Adriel exige (NÃO quebrar)

1. **Nunca redesenhar os desenhos dele.**
   - O traço do tatu (esboço/xilogravura) é sagrado.
   - Só mudam a cor e o acabamento.
2. Não mudar trabalho existente sem ele pedir.
3. Não apagar arquivos dele sem permissão.
4. Senhas e logins são feitos por ele, nunca por você.
5. Não subir arquivos locais em hospedagem de terceiros para gerar URL pública.
6. Fachada e LED, vídeo final e landing page ficam **para depois**.
7. Ele mesmo sobe a entrega no Google Drive.
8. Ele quer rapidez. Responda curto e sem enrolação.
9. Quando ele disser "para", pare na hora.

---

## 2. Histórico rápido do projeto

- Orçamento aprovado em 2026-12-03, no valor de R$ 600 (300 + 300).
- O mascote era um calango. **Virou tatu.**
- Houve 3 propostas de logo:
  - **V1:** tatu em xilogravura.
  - **V2:** tatu de perfil, com casco em escamas e chope, sobre um pôr do sol.
  - **V3:** calango.
- **O Gabriel escolheu a V2.** A logo principal é a do pôr do sol com o tatu de perfil.
  - Fonte: `v2/logo` (HTML + PNGs).
  - As variações também vão para a entrega:
    - viva;
    - círculo verde;
    - sem mascote;
    - sombra;
    - tatu de camisa florida.
- Cores: o Gabriel escolheu a **versão F (limão)**. Está em `ENTREGA/cores.json`, que é a **única fonte das cores**:

  | Cor | Código |
  |---|---|
  | tomate | `#F51F12` |
  | manga | `#FFE100` |
  | bandeira | `#1E7F4A` |
  | creme | `#F6EFE3` |
  | tinta | `#1E1914` |
  | poente (gradiente) | `#D80C08 → #FF2614 → #FFAA00` |

- Fontes: **Alfa Slab One** para títulos e **Oswald** para textos. Ambas são OFL. Os arquivos estão em `ENTREGA/_build/fonts` e na pasta 07.
- O nome na logo é "MORMAÇO / BAR E PETISCARIA". Nada de "Boteco Brasileiro".

Mais contexto do cliente está em `_contexto/memoria-mormaco.md`: briefing, fachada de esquina e LED misto. Esse arquivo é a memória completa da sessão anterior.

---

## 3. Estrutura do repositório

```
final/                     ← raiz do repo
├─ HANDOFF.md              ← este arquivo
├─ _contexto/              ← memória do projeto + PDFs de prévias antigas
├─ ENTREGA/
│  ├─ cores.json           ← cores oficiais (mude só aqui)
│  ├─ MORMAÇO · IDENTIDADE VISUAL/   ← A ENTREGA AO CLIENTE (pastas 01–12)
│  ├─ _previas/            ← miniaturas para revisão
│  └─ _build/              ← scripts Python que GERAM a entrega
├─ zipar.py                ← gera o ZIP (rode com cwd = ENTREGA)
├─ v2/                     ← fontes da logo V2 (logo/, estrutura/, video/, reel/ etc.)
├─ v3/, calango/, variacao_*/, fachada/, led/ …  ← histórico e propostas antigas
```

### Pastas da entrega: `ENTREGA/MORMAÇO · IDENTIDADE VISUAL/`

- **01 LEIA-ME:** PDF de 5 páginas, gerado por `docs.py`.
- **02 MANUAL DA MARCA:** PDF de 13 páginas, gerado por `docs.py`.
- **03 APRESENTAÇÃO:** PDF de 11 páginas, gerado por `docs.py`.
- **04 LOGO:** cinco subpastas, gerada por `entrega_logos.py`. Cada logo sai em PNG transparente, PDF recortado, .ai, .svg e jpg com fundo creme.
  - `1 Principal`
  - `2 Selo`
  - `3 Horizontal`
  - `4 Uma cor`
  - `5 Variações`
- **05 ÍCONE E SELO:** ícone do tatu, ícone "C", favicon, versões de 512/180/32 px e selo carimbo.
- **06 MASCOTE**
- **07 FONTES E ESPECIFICAÇÕES:** pasta nova, gerada por `spec.py`.
  - `MORMAÇO · ESPECIFICAÇÕES TÉCNICAS.pdf`, com 9 páginas:
    - fontes;
    - escala tipográfica para Instagram, impressos e site;
    - cores com contraste;
    - regras da logo;
    - medidas de produção;
    - nomes dos arquivos.
  - `Cores/`
  - `Fontes/`
  - `Para o site/`: tokens CSS e JSON, com as fontes.
  - `mormaco-ficha-tecnica.txt`
- **08 GRAFISMOS E ESTAMPA**
- **09 MOCKUPS**
- **10 EDITÁVEIS:** SVG com texto editável, camadas PNG e LEIA-ME.
- **11 REDES SOCIAIS:** posts, stories e destaques.
- **12 EXTRA · SITE E SISTEMA FUTURO:** mockup do cardápio digital, para vender o site depois.

**O ZIP NÃO está no git:** `MORMAÇO · IDENTIDADE VISUAL.zip` tem cerca de 262 MB, mais que o limite do GitHub. Para refazer:

```
cd ENTREGA && python ../zipar.py
```

### Scripts em `ENTREGA/_build/`

Todos leem `cores.json` através de `marca.py`.

- `marca.py`: base comum. Exporta C, FONTES, R, CORES e as funções rgb e cmyk.
- `logos.py`: recolore a logo V2 e gera os PNGs em `assets/`.
- `entrega_logos.py`: gera as pastas 04, 05 e 10.
- `cores.py`: gera a paleta (.ase, .pdf e .png) em `07/Cores`.
- `grafismos.py`, `estampa.py` e `vetor.py`: geram a pasta 08.
- `mockups.py`: gera a pasta 09.
- `redes.py`: gera a pasta 11 e os PDFs para o Canva em `_tpl/canva_*.pdf`.
- `digital.py`: gera a pasta 12. Inclui os mockups, a função `quadro()` (3 telas) e a capa.
- `docs.py`: gera as pastas 01, 02 e 03.
- `spec.py`: gera a pasta 07 (PDF técnico, tokens e ficha).
- `textos.py`: guarda os textos e a lista `PASTAS`.
- `preview.py`, `render.py`, `mascaras.py`: auxiliares.

### Pegadinhas técnicas (já resolvidas, não repita o erro)

1. **Chrome headless e caracteres especiais.** O Chrome que gera os PNGs e PDFs **não lê nem grava** em caminhos com "Ç" ou "·". Renderize em `_build/_tpl` ou numa pasta temporária, depois copie ou mova. Imagens usadas em HTML vão para `_tpl/docs/img` com nomes ASCII curtos, como `post_1.jpg`.
2. **zipar.py.** Precisa rodar com cwd = `ENTREGA`. Se não, sai zerado.
3. **Vetores.** Para recortar PDF use pymupdf com cropbox. Para SVG use `get_svg_image(text_as_path=True)`. O arquivo .ai é uma cópia do PDF.
4. **O tatu dentro dos vetores é raster de alta resolução.** Textos e formas são vetor. O Adriel já sabe disso.
5. **Ordem do digital.py.** O bloco principal tem que ficar no fim do arquivo. Antes ele estava no começo e dava NameError.

---

## 4. ONDE PAREI: Canva (kit editável no Canva Pro do Adriel)

**Objetivo:** deixar no Canva os modelos editáveis (cerca de 10 posts, cerca de 10 stories e destaques), organizados numa pasta, mais o Brand Kit.

### Já feito

- **Pasta criada no Canva:** "Mormaço · Bar e Petiscaria", id `FAHdQCIhTKk`. Link: https://www.canva.com/folder/FAHdQCIhTKk
- **5 PDFs importados como designs EDITÁVEIS dentro dessa pasta.** Foi pelo Chrome do Adriel: menu "Adicionar novo" → "Fazer upload de arquivos" na pasta, com o file_upload do Claude in Chrome. O limite é de 10 MB por envio.

  | Design | ID | Páginas |
  |---|---|---|
  | `canva_post.pdf` | `DAHdQfjgnCY` | 10 posts 1080×1350 |
  | `canva_story.pdf` | `DAHdQQBhiF8` | 10 stories 1080×1920 |
  | `canva_post-foto.pdf` | `DAHdQT1ZnD0` | 10 |
  | `canva_story-foto.pdf` | `DAHdQZcDzE4` | 10 |
  | `canva_destaques.pdf` | `DAHdQVOJSiQ` | 6 capas de destaque |

- **Logos enviadas para os Uploads do Canva** pelo conector, que retornou estes mediaIds. O conector **não deixou movê-las** para a pasta: o erro foi "Not allowed to access this folder".

  | Logo | mediaId |
  |---|---|
  | principal | `MAHdQKRpOYc` |
  | selo | `MAHdQKPK1jI` |
  | horizontal | `MAHdQDlULEk` |
  | uma-cor tinta | `MAHdQGOc5c4` |
  | uma-cor creme | `MAHdQJCUye8` |
  | ícone tatu | `MAHdQGB_MeE` |

- As fontes e cores dos designs importados vieram **corretas**: Alfa Slab One e Oswald foram reconhecidas.

### Problema encontrado e NÃO salvo

Na importação, o Canva juntou textos próximos num bloco só, com entrelinha 2.5 e justificado. Isso quebrou estas páginas:

- `canva_post` pág. 2 (HAPPY HOUR): ficou "HOUR17HATÉ20H" grudado.
- `canva_post` pág. 3 (Isca de Tilápia): a descrição veio junto com o "R$", que sumiu do preço.
- `canva_story` pág. 2 (HAPPY HOUR): o mesmo problema.
- `canva_story` pág. 7 (INAUGURAÇÃO): entrelinha apertada.
- Ajustes leves: kicker colado no título em alguns posts (pág. 9 e 10) e a linha sob HORÁRIOS (pág. 4). Não é urgente.
- **`canva_post-foto` e `canva_story-foto` ainda NÃO foram revisados.** Provavelmente têm os mesmos problemas nas mesmas páginas.

Eu tinha corrigido essas páginas via `edit-design` (transactions abertas), **mas o Adriel mandou parar antes de salvar (commit).** Essas edições **foram descartadas, nada foi salvo.** Os designs estão como vieram da importação.

### Correção que funcionou (refazer)

Use o conector Canva (`read-design` com `open_transaction: true`, depois `edit-design`).

**HAPPY HOUR (post pág. 2 e story pág. 2):**

1. `find_and_replace_text`: "HOUR" → "HOUR\n".
2. No post, também "ATÉ" → " ATÉ ".
3. `format_text` com `line_height` 1.15 e `text_align` center.
4. `resize` da largura para 920.
5. `position`: top cerca de 600 no post e cerca de 840 no story, left 80.
6. No story, subir @MORMACOBAR para top 1440.

**Isca de Tilápia (post pág. 3):**

1. `replace_text` da descrição: "Empanada na hora, com molho tártaro da casa e limão."
2. `format` com font_size 64 e line_height 0.75, largura 400, position 950/80.
3. No preço, `find_and_replace` de "39,90" por "R$ 39,90", com align end, largura 560 e position 930/440.

**INAUGURAÇÃO (story pág. 7):**

1. `format` com line_height 1.25.
2. Largura 1070, position top 900 / left 5. Com largura menor, quebra "INAUGURAÇÃ/O".

**Atenção:** o `edit-design` exige **mostrar a prévia e ter OK do usuário antes do `commit`**. Mostre as miniaturas e peça um "pode salvar" de uma vez para tudo.

### Falta fazer no Canva

1. Refazer e salvar as correções acima. Revisar e corrigir também `post-foto` e `story-foto`.
2. Renomear os designs, por exemplo:
   - "Mormaço · Posts"
   - "Mormaço · Stories"
   - "Mormaço · Posts com foto"
   - "Mormaço · Stories com foto"
   - "Mormaço · Capas de destaque"

   Use `edit-design` → `update_title`, ou o "Renomear" da pasta no Chrome.
3. Colocar as logos na pasta. Pelo Chrome, suba os PNGs de `ENTREGA/MORMAÇO · IDENTIDADE VISUAL/04 LOGO/...` pelo "Fazer upload de arquivos" **dentro da pasta**. As que já estão em Uploads podem ficar lá.
4. **Brand Kit** (no Canva: Marca → Kit de marca). O conector não cria Brand Kit, então faça pelo Chrome:
   - cores do `cores.json`;
   - fontes: Alfa Slab One para título e Oswald para texto;
   - logos.
5. Por fim, mandar ao Adriel os links da pasta e dos designs.

---

## 5. Pendências gerais (depois do Canva)

- Fachada e logo de LED, deixadas por último:
  - Esquina com 3 faces de 1,5 m de altura: a frente tem cerca de 15–17 m e cada lateral cerca de 6 m.
  - No centro da face grande vai só "MORMAÇO".
  - Nas quinas, a logo vai em LED. O tatu fica impresso em ACM com luz por trás. O neon vai só no contorno do sol e nas faixas, e o nome é letra caixa.
  - **Não usar** neon no traço do tatu: o Adriel achou horrível.
  - Ver `_contexto/memoria-mormaco.md` e as pastas `fachada/` e `led/`.
- Vídeo final e landing page da entrega. Já existem um vídeo e um reel da V2 em HyperFrames (`v2/video` e `v2/reel`), que podem ser reaproveitados.
- Opcional: upscale dos mockups com Crisp (Recraft).
- Depois de qualquer mudança, regerar e rodar `cd ENTREGA && python ../zipar.py`.

---

## 6. Ferramentas que o Adriel tem conectadas

- Canva Pro: conector MCP + Chrome.
- Recraft, Figma, Magnific e Freepik.
- Claude in Chrome. O Chrome dele já está logado no Canva.
- HyperFrames, para vídeo.

Python com pymupdf e Pillow, e o Chrome headless, já são usados pelos scripts.
