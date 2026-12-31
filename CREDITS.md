# Créditos e Licenças — Data Journey

## Licenciamento Dual do Projeto

- **Código-fonte e Motores Educativos** (`game/engines/`, infraestrutura e scripts de sistema): licenciados sob **Apache License 2.0** (ver `LICENSE`). As falas e os textos didáticos em `game/engines/screenplay/` e `game/engines/data/glossary_ch*.py` ficam **fora** da Apache 2.0: são conteúdo criativo.
- **Conteúdo Criativo Original** (roteiro, diálogos, personagens, universo *PixelNeko Studios* / *Starlight Chronicles*, arte final e áudio original): **Todos os Direitos Reservados** ao criador do projeto.
- **Ativos de Terceiros:** cada fonte, música, efeito sonoro, pacote visual ou voz sintética segue estritamente sua licença de origem listada na tabela abaixo.

---

## Registro de Ativos de Terceiros

| Categoria | Ativo / Arquivo | Origem / Autor | Licença | Uso / Observações |
| :--- | :--- | :--- | :--- | :--- |
| **Tipografia** | `game/fonts/MPLUS1p-Regular.ttf`, `game/fonts/MPLUS1p-Bold.ttf` | The M+ Project Authors, via github.com/google/fonts (`ofl/mplus1p`) | SIL Open Font License 1.1 (texto em `game/fonts/OFL-MPLUS1p.txt`) | Fonte principal Latin (PT-BR/EN) + CJK (JA). Fallback automático para `DejaVuSans.ttf` se o arquivo faltar. |
| **Tipografia Mono** | `game/fonts/JetBrainsMono-Regular.ttf` (fallback: `DejaVuSans.ttf`) | The JetBrains Mono Project Authors, via github.com/JetBrains/JetBrainsMono / DejaVu embutida no Ren'Py | SIL OFL 1.1 (texto em `game/fonts/OFL-JetBrainsMono.txt`) / DejaVu License | Código, identificadores técnicos e tabelas em inglês simples. |
| **Placeholders** | `game/images/placeholders.rpy` | Gerados via Ren'Py (`Composite`/`Solid`) | Apache 2.0 | Temporários para Fases 2B–3; substituíveis por PNGs finais sem alterar roteiro. |
| **Sprites, Cenários, Cover & Ícone (Piloto / M1)** | `game/images/characters/*.png`, `game/images/backgrounds/*.png`, `game/images/manga_panels/*.png`, `game/gui/window_icon.png`, `art/promo/cover.png`, `art/promo/icon.png`, `icon.ico`, `tools/masters/*.jpg` | Gerados por IA. **NovelAI Diffusion V5**, pelos metadados dos originais em `art/raw/characters/`: `lia_explain`, `lia_game`, `lia_happy`, `lia_panic`, `lia_peace`, `lia_vibe`, `yara_explain`, `yara_looking`, `yara_panic`, `yara_shy`, `yara_vibe`. **Nano Banana**, usado pelo `agy` (2026-12-26 a 2026-12-30; arquivos sem metadados): `lia_neutral`, `lia_blush`, `lia_sad`, `yara_happy`, `yara_sad`, `dalva_neutral`, `dalva_grin`, `dalva_stern`, `dalva_quiet`, `iris_neutral`, `iris_explaining`, `iris_happy`, `iris_panic`, `iris_blush`, `iris_sad`, `maya_neutral`, `maya_explaining`, `maya_happy`, `maya_shock`, `maya_blush`, `maya_sad`, `visitor_back`, mestres `tools/masters/dalva_master.jpg`, `iris_master.jpg`, `maya_master.jpg`, cenários, painéis, capa e ícone. Prompts em `openspec/specs/manga-assets-pipeline/prompts.md` e `openspec/specs/story-script/assets.md` | Todos os Direitos Reservados (conteúdo do jogo) | Declarar como conteúdo gerado por IA na página do itch.io e na Steam. Antes de publicar, conferir os termos comerciais do plano usado em cada ferramenta. |
| **Mapa da cidade (provisório)** | `game/images/backgrounds/city_map.svg` | Desenho vetorial próprio, feito por código com assistência de IA (Claude), sem material de terceiros | Todos os Direitos Reservados (conteúdo do jogo) | Fundo do mapa até existir `city_map.png`. |
| **Efeitos sonoros** | `game/audio/sfx/alert.ogg`, `game/audio/sfx/click.ogg`, `game/audio/sfx/pass.ogg`, `game/audio/sfx/fail.ogg`, `game/audio/sfx/affinity.ogg`, `game/audio/sfx/chat_message.ogg` | Sintetizados por código próprio (`tools/make_sfx.py`), sem gravação nem amostra de terceiros | Todos os Direitos Reservados (conteúdo do jogo) | Alerta, clique, acerto, erro, afinidade e mensagem do NekoSlack. Para mudar um som, ajuste as notas no gerador e rode de novo. |
| **Música (provisória)** | `game/audio/bgm/office_slice_of_life.ogg`, `game/audio/bgm/challenge_focus.ogg` | Compostas e sintetizadas por código próprio (`tools/make_bgm.py`), sem gravação nem amostra de terceiros | Todos os Direitos Reservados (conteúdo do jogo) | Escritório/menu e desafios. Podem ser trocadas por faixas licenciadas no mesmo caminho. |

> **Regra obrigatória:** nenhum asset externo (sprite, cenário, BGM, SFX ou voz VOICEVOX) pode ser adicionado à pasta `game/` sem antes ter sua origem, autor e termos comerciais registrados nesta tabela.
