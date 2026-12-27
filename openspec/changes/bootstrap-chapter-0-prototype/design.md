# Design Técnico: Estrutura Ren'Py e Protótipo do Capítulo 0

## Contexto

O projeto usa **Ren'Py 8.x** (baseado em Python 3) como engine principal. Como o criador é iniciante em Ren'Py e o jogo terá vários módulos técnicos crescendo ao longo do tempo, a arquitetura precisa ser extremamente simples de navegar e modular desde o dia 1.

## Decisões Arquiteturais

### 1. Separação limpa dentro de `game/`

```text
data-journey/
├── openspec/                        # Especificações e planejamento vivo (OpenSpec)
└── game/                            # Diretório padrão do projeto Ren'Py
    ├── script.rpy                   # Ponto de entrada (start) e roteamento de capítulos
    ├── options.rpy                  # Configurações do jogo (título, resolução 1920x1080, build)
    ├── gui.rpy                      # Estilização visual padrão/customizada da UI
    ├── state/
    │   └── player_state.rpy         # Variáveis default: afinidade, cargo, caderno, flags
    ├── chapters/
    │   └── ch00_prologue.rpy        # Roteiro isolado do Capítulo 0 (Prólogo)
    ├── screens/
    │   ├── manga_panel.rpy          # Tela de explicação visual estilo Guia Mangá
    │   ├── laptop_challenge.rpy     # Tela do "Notebook do Estagiário" (desafios in-game)
    │   └── notebook_glossary.rpy    # Tela do "Caderno do Estagiário" (glossário)
    ├── engines/
    │   ├── __init__.py
    │   └── challenges/backpack_filter/ # Motor Python puro para o desafio visual de regras (IF/ELSE) do Cap. 0
    ├── images/
    │   ├── backgrounds/             # Cenários (1920x1080) — placeholders substituíveis
    │   ├── characters/              # Sprites por personagem e expressão
    │   └── manga_panels/            # Diagramas/quadrinhos explicativos
    ├── audio/
    │   ├── bgm/                     # Músicas de fundo
    │   ├── sfx/                     # Efeitos sonoros
    │   └── voice/                   # Dublagem / clipes de voz em japonês (config.auto_voice)
    ├── fonts/                       # Fonte CJK+Latin (Noto Sans JP / M PLUS 1p) para PT-BR, EN e JA
    └── tl/                          # Traduções nativas do Ren'Py (english/, japanese/)
```

### 2. Localização Multi-Idioma (PT-BR / EN / JA) e Vozes em Japonês

- **Idioma base do script:** PT-BR nos arquivos `.rpy`, com todas as strings de UI encapsuladas em `_("...")` e traduções gerenciadas nativamente em `game/tl/english/` e `game/tl/japanese/`.
- **Desafios técnicos multi-idioma:** enunciados, dicas progressivas, feedback das mentoras e entradas do Caderno do Estagiário ficam em dicionários localizados (`pt_br`, `en`, `ja`). Já os identificadores técnicos (código, variáveis, tabelas/colunas e tokens de saída como `rarity`, `"LOCK_SSR"`, `"KEEP"`, `"SELL"`) permanecem sempre em **Inglês simples** para manter validação única entre idiomas e refletir o mercado real de dados.
- **Vozes em Japonês:** habilitar `define config.auto_voice = "audio/voice/{id}.ogg"` para acoplamento automático por linha de diálogo, mantendo também suporte a clipes curtos de reação (`voice "audio/voice/yara_hmph.ogg"`).

### 3. Isolamento da lógica Python em `game/engines/` (POO Limpa + Controllers Testáveis)

- Toda validação de desafios, progressão, glossário e controle de estado de telas interativas vive em classes Python puras dentro de `game/engines/` (zero dependência de `renpy.*`):
  - `base.py` / `registry.py`: contrato abstrato `BaseChallengeEngine(ABC)` + `ChallengeRegistry` central — cada arco (0 a 6) registra seu motor sem criar `if/elif` monolíticos nas telas.
  - `game/engines/challenges/backpack_filter/`: `BackpackFilterEngine(BaseChallengeEngine)` + `BackpackFilterSession` (controller/ViewModel testável para todas as ações da tela `laptop_challenge.rpy`).
  - `glossary.py`: `GlossaryCatalog` + `MangaDeckSession` (catálogo localizado PT-BR/EN/JA para `manga_panel.rpy` e `notebook_glossary.rpy`).
  - `progression.py`: `ProgressionService` (Ranks 0–5, cargos localizados, Bond Events, Maestria `S/A/B` e trava anti-farm).
- **Regra de ouro Save-Safe:** objetos POO vivem em `game/engines/` e em variáveis locais transitórias de telas (`Session`), enquanto o estado persistido em `game/state/player_state.rpy` (`default`) permanece em **tipos simples (`dict`, `list`, `str`, `int`)** para garantir Save/Load e Rollback 100% compatíveis entre atualizações do jogo.
- **Benefício:** 100% da lógica de negócios e de interação de UI é verificada em milissegundos via `unittest` fora do Ren'Py, mantendo `.rpy` enxutos (1 tela por arquivo; 1 episódio por arquivo).

### 4. Padrão de Estado do Jogador

- Usar `default` do Ren'Py em `game/state/player_state.rpy` (conforme `openspec/specs/progression-and-affinity/spec.md`) para que o sistema nativo de Save/Load e Rollback do Ren'Py funcione automaticamente sem código extra:
  - `default player_name = DEFAULT_PLAYER_NAME` (`"Ren"`) *(editável pelo jogador no início do Cap. 0)*
  - `default player_role_id = DEFAULT_ROLE_ID` e `default player_role = "Aspirante Zero"` (id estável + título PT-BR para saves antigos)
  - `default current_chapter_label = DEFAULT_CHAPTER_LABEL` (marcado com `_()` e exibido com `!t`)
  - `default show_vn_hud = False` e `default known_mentors = []` (HUD sem spoiler)
  - `default affinity_points = {"yara": 0, "lia": 0, "dba": 0, "analytics": 0}`
  - `default completed_bond_events = []` e `default available_bond_events = []`
  - `default challenge_mastery = {}`
  - `default unlocked_notes = []`
  - `default last_challenge_rank = None`, `default last_challenge_delta = 0`, `default last_challenge_failed_attempts = 0` (resultado do último desafio, preenchido por `dj_run_challenge`)
  - `default ch00_rank = RANK_B` e `default ch00_lobby_focus = CH00_LOBBY_POSTER` (estado do Cap. 0)
  - `persistent.unlocked_endings = set()`, `persistent.show_affinity_toast = True`, `persistent.reduce_motion = False`

### 5. Placeholders com Nomenclatura Definitiva

- Todos os arquivos temporários seguirão o padrão `<categoria>/<nome>_<estado>.png` (ex.: `characters/yara_neutral.png`, `characters/lia_excited.png`, `backgrounds/pixelneko_lobby.png`).
- Caso uma imagem ainda não exista durante o protótipo inicial, o Ren'Py pode usar `Solid(...)` ou `Composite(...)` nomeados com `image`, garantindo que o jogo rode sem erro desde o primeiro minuto.

## Riscos e Mitigações

- **Risco:** Jogador iniciante absoluto travar no 1º desafio se precisar digitar Python sem base prévia.
  - **Mitigação:** O Capítulo 0 usa montador visual de regras clicáveis (`IF / ELIF / ELSE` com setas de ordem) via `game/engines/challenges/backpack_filter/`, com 3 níveis progressivos de dicas e zero punição; código Python digitado entra apenas no Capítulo 1+.
- **Risco:** Quebra de caracteres japoneses ou inconsistência de validação entre PT-BR, EN e JA.
  - **Mitigação:** Fonte `M PLUS 1p` desde o Dia 1, strings de UI em `_("...")` + `game/tl/`, identificadores técnicos sempre em Inglês simples (`rarity`, `"LOCK_SSR"`, `"KEEP"`, `"SELL"`).
- **Risco:** Escopo do Capítulo 0 crescer demais antes de ficar jogável.
  - **Mitigação:** MoSCoW rígido (~20 min, 12 painéis Guia Mangá em 3 notas, trio de desafios por clique — ampliado em 2026-12-23, placeholders substituíveis).

## Game Design Review (Gate 2A — Aprovado em 2026-12-22)

Auditoria realizada com base no checklist de `game-design-gdd`:
- [x] **Alinhamento aos 3 Pilares:** Prática real in-game (Filtro de Mochila), humor/carinho antes de jargão (Yara vs Lia + 4 painéis Guia Mangá) e Vertical Slice contido.
- [x] **Core Loop Fechado:** Perrengue (Open House) -> Guia Mangá -> Desafio Visual -> Reação, Toast `+N ♪`, Rank `S/A/B` e gancho pro Cap. 1.
- [x] **Consistência MDA:** Regras de ordem `IF/ELSE` + erro cômico ao vender SSR geram humor, aprendizado real e motivação emocional.
- [x] **Elenco & Pacing:** Gancho < 2 min, apenas 2 mentoras no prólogo (Yara + Lia), *Voice Cards* definidos, máx. 4 painéis teóricos antes da prática.
- [x] **Zero Beco Sem Saída (Flow):** 3 níveis de dicas + Caderno consultável sem perder rascunho + Maestria `S/A/B` sem Game Over.
- [x] **Plataforma & Portabilidade:** 100% Python puro + `sqlite3` (PC-first, pronto para Web/Android futuro).
- [x] **Doc-Sync Completo:** Todos os 8 specs vivos em `openspec/specs/` + `beat-sheet.md` + `design.md` sincronizados e prontos para implementação na Fase 2B.
