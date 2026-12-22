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
    │   └── backpack_filter_engine.py # Motor Python puro para o desafio visual de regras (IF/ELSE) do Cap. 0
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
- **Desafios técnicos multi-idioma:** enunciados, dicas progressivas, feedback das mentoras e entradas do Caderno do Estagiário ficam em dicionários localizados (`pt_br`, `en`, `ja`). A sintaxe de programação (Python/SQL/PySpark) permanece padrão internacional, enquanto saídas esperadas específicas (ex.: classificação do Filtro de Mochila) aceitam o rótulo do idioma ativo (ou identificador normalizado) sem quebrar testes.
- **Vozes em Japonês:** habilitar `define config.auto_voice = "audio/voice/{id}.ogg"` para acoplamento automático por linha de diálogo, mantendo também suporte a clipes curtos de reação (`voice "audio/voice/yara_hmph.ogg"`).

### 3. Isolamento da lógica Python em `game/engines/`

- Toda validação de desafios (execução segura de lógica/Python agora; SQL/DuckDB, APIs, DAGs e PySpark no futuro) ficará em módulos Python puros dentro de `game/engines/`.
- Benefício: podemos escrever testes unitários automatizados em Python puro fora do Ren'Py para garantir que os desafios nunca quebrem, mantendo os arquivos `.rpy` focados apenas em história e interface.

### 4. Padrão de Estado do Jogador

- Usar `default` do Ren'Py em `game/state/player_state.rpy` para que o sistema nativo de Save/Load e Rollback do Ren'Py funcione automaticamente sem código extra:
  - `default player_name = "Ren"` *(editável pelo jogador no início do Cap. 0)*
  - `default player_role = "Aspirante Zero"`
  - `default affinity = {"yara": 0, "lia": 0, "dba": 0, "analytics": 0}`
  - `default unlocked_notes = []`

### 5. Placeholders com Nomenclatura Definitiva

- Todos os arquivos temporários seguirão o padrão `<categoria>/<nome>_<estado>.png` (ex.: `characters/yara_neutral.png`, `characters/lia_excited.png`, `backgrounds/pixelneko_lobby.png`).
- Caso uma imagem ainda não exista durante o protótipo inicial, o Ren'Py pode usar `Solid(...)` ou `Composite(...)` nomeados com `image`, garantindo que o jogo rode sem erro desde o primeiro minuto.

## Riscos e Mitigações

- **Risco:** Jogador iniciante absoluto travar no 1º desafio se precisar digitar Python sem base prévia.
  - **Mitigação:** O Capítulo 0 usa montador visual de regras clicáveis (`IF / ELIF / ELSE` com setas de ordem) via `backpack_filter_engine.py`, com 3 níveis progressivos de dicas e zero punição; código Python digitado entra apenas no Capítulo 1+.
- **Risco:** Quebra de caracteres japoneses ou inconsistência de validação entre PT-BR, EN e JA.
  - **Mitigação:** Fonte `M PLUS 1p` desde o Dia 1, strings de UI em `_("...")` + `game/tl/`, identificadores técnicos sempre em Inglês simples (`rarity`, `"LOCK_SSR"`, `"KEEP"`, `"SELL"`).
- **Risco:** Escopo do Capítulo 0 crescer demais antes de ficar jogável.
  - **Mitigação:** MoSCoW rígido (~10–12 min, 4 painéis Guia Mangá, 1 desafio visual, placeholders substituíveis).

## Game Design Review (Gate 2A — Aprovado em 2026-12-22)

Auditoria realizada com base no checklist de `game-design-gdd`:
- [x] **Alinhamento aos 3 Pilares:** Prática real in-game (Filtro de Mochila), humor/carinho antes de jargão (Yara vs Lia + 4 painéis Guia Mangá) e Vertical Slice contido.
- [x] **Core Loop Fechado:** Perrengue (Open House) -> Guia Mangá -> Desafio Visual -> Reação, Toast `+N ♪`, Rank `S/A/B` e gancho pro Cap. 1.
- [x] **Consistência MDA:** Regras de ordem `IF/ELSE` + erro cômico ao vender SSR geram humor, aprendizado real e motivação emocional.
- [x] **Elenco & Pacing:** Gancho < 2 min, apenas 2 mentoras no prólogo (Yara + Lia), *Voice Cards* definidos, máx. 4 painéis teóricos antes da prática.
- [x] **Zero Beco Sem Saída (Flow):** 3 níveis de dicas + Caderno consultável sem perder rascunho + Maestria `S/A/B` sem Game Over.
- [x] **Plataforma & Portabilidade:** 100% Python puro + `sqlite3` (PC-first, pronto para Web/Android futuro).
- [x] **Doc-Sync Completo:** Todos os 8 specs vivos em `openspec/specs/` + `beat-sheet.md` + `design.md` sincronizados e prontos para implementação na Fase 2B.
