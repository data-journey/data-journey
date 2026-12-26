# Créditos e Licenças — Data Journey

## Licenciamento Dual do Projeto

- **Código-fonte e Motores Educativos** (`game/engines/`, infraestrutura e scripts de sistema): licenciados sob **Apache License 2.0** (ver `LICENSE`).
- **Conteúdo Criativo Original** (roteiro, diálogos, personagens, universo *PixelNeko Studios* / *Starlight Chronicles*, arte final e áudio original): **Todos os Direitos Reservados** ao criador do projeto.
- **Ativos de Terceiros:** cada fonte, música, efeito sonoro, pacote visual ou voz sintética segue estritamente sua licença de origem listada na tabela abaixo.

---

## Registro de Ativos de Terceiros

| Categoria | Ativo / Arquivo | Origem / Autor | Licença | Uso / Observações |
| :--- | :--- | :--- | :--- | :--- |
| **Tipografia** | `game/fonts/MPLUS1p-Regular.ttf`, `game/fonts/MPLUS1p-Bold.ttf` | The M+ Project Authors, via github.com/google/fonts (`ofl/mplus1p`) | SIL Open Font License 1.1 (texto em `game/fonts/OFL-MPLUS1p.txt`) | Fonte principal Latin (PT-BR/EN) + CJK (JA). Fallback automático para `DejaVuSans.ttf` se o arquivo faltar. |
| **Tipografia Mono** | `game/fonts/JetBrainsMono-Regular.ttf` (fallback: `DejaVuSans.ttf`) | The JetBrains Mono Project Authors, via github.com/JetBrains/JetBrainsMono / DejaVu embutida no Ren'Py | SIL OFL 1.1 (texto em `game/fonts/OFL-JetBrainsMono.txt`) / DejaVu License | Código, identificadores técnicos e tabelas em inglês simples. |
| **Placeholders** | `game/images/placeholders.rpy` | Gerados via Ren'Py (`Composite`/`Solid`) | Apache 2.0 | Temporários para Fases 2B–3; substituíveis por PNGs finais sem alterar roteiro. |
| **Sprites, Cenários, Cover & Ícone (Piloto / M1)** | `game/images/characters/*.png`, `game/images/backgrounds/*.png`, `game/images/manga_panels/*.png`, `game/gui/window_icon.png`, `art/promo/cover.png`, `art/promo/icon.png`, `icon.ico` | Gerados por IA controlada por referência (**Nano Banana**) com prompts originais em `openspec/specs/manga-assets-pipeline/prompts.md` | Todos os Direitos Reservados (conteúdo do jogo) | Declarar transparentemente como conteúdo gerado por IA caso publicado na Steam (política de *AI Disclosure* da Fase 1). |
| **Efeitos sonoros** | `game/audio/sfx/alert.ogg`, `game/audio/sfx/click.ogg`, `game/audio/sfx/pass.ogg`, `game/audio/sfx/fail.ogg`, `game/audio/sfx/affinity.ogg` | Sintetizados por código próprio (`tools/make_sfx.py`), sem gravação nem amostra de terceiros | Todos os Direitos Reservados (conteúdo do jogo) | Alerta, clique, acerto, erro e afinidade. Para mudar um som, ajuste as notas no gerador e rode de novo. |

> **Regra obrigatória:** nenhum asset externo (sprite, cenário, BGM, SFX ou voz VOICEVOX) pode ser adicionado à pasta `game/` sem antes ter sua origem, autor e termos comerciais registrados nesta tabela.
