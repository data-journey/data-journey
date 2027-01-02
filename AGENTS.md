# AGENTS.md — Regras do Projeto Data Journey

Este arquivo define as regras permanentes de arquitetura, narrativa, processo e qualidade para qualquer agente trabalhando no repositório **Data Journey**.

---

## 1. Sobre o Projeto
- **Título de trabalho:** Data Journey
- **Gênero & Tom:** Visual Novel educativa estilo *Guia Mangá* + comédia e romance *slice-of-life* (harém, classificação **12+**, zero conteúdo NSFW).
- **Cenário:** **PixelNeko Studios** (startup de games famosa pelo RPG Gacha **Starlight Chronicles**), em contagem regressiva de 7 semanas para o **Mega Evento de Aniversário de 1 Ano**.
- **Engine & Plataforma:** **Ren'Py 8.x (Python 3)**, PC-first (Windows/Linux/macOS), 100% offline, projetado em Python puro para portabilidade futura (Web/Android).
- **Idiomas:** Vozes das personagens em **Japonês (JA)**; UI, diálogos, enunciados e dicas em **PT-BR (base)**, **EN** e **JA**; código, variáveis, tabelas/colunas e tokens de saída sempre em **Inglês simples**.

---

## 2. Fonte Única da Verdade (OpenSpec)
Toda decisão criativa, técnica e de escopo vive em **`openspec/`**:
- Leia `openspec/config.yaml` e os specs relevantes em `openspec/specs/` antes de propor ou implementar mudanças.
- Acompanhe a mudança ativa em `openspec/changes/<change>/` (`proposal.md`, `design.md`, `specs/`, `tasks.md`).
- **Doc-Sync obrigatório:** qualquer alteração aprovada de design, narrativa, sistema ou arquitetura deve ser sincronizada no `openspec/` no mesmo turno.
- **Manual humano (`docs/`):** explica como o projeto funciona e traz as receitas (roteiro, micro-engine, capítulos). Mudou um *como fazer* (pasta, peça ou passo de receita)? Atualize o guia de `docs/` no mesmo commit.

---

## 3. Skills & Agentes Especialistas do Repositório (Usar Sempre!)
Antes de atuar em cada domínio, carregue e siga a skill correspondente em `.agents/skills/`:
1. **`game-design-gdd`** — Direção Sênior de Game Design, Ciclo de Vida (6 fases e *Stage Gates*), Pilares de Design, Core Loop, MDA, MoSCoW e Game Design Review.
2. **`level-design`** — Direção Sênior de Level Design, arquitetura de desafios/puzzles (*Kishotenketsu*), curva de dificuldade/Flow Channel, orçamento de carga cognitiva, taxonomia de erros diagnósticos, dicas em 3 níveis e auditoria anti-exploit.
3. **`narrative-design`** — Direção Sênior de Narrative Design, arquitetura macro de arcos/temporadas, densidade de agência do jogador (5–7 escolhas de fala por episódio, mais as rodas de perguntas), equilíbrio matemático de escolhas, *Tronco Comum + Bond Events*, arcos emocionais (Ranks 1–5) e integração narrativa Ren'Py 8.x.
4. **`storytelling-dialogue`** — Direção Sênior de Diálogos (*Voice Cards* / Teste do Crachá Coberto, Subtexto/Iceberg, *Boke/Tsukkomi* + The Beat, caixas curtas de 1–3 linhas e revisão obrigatória *Anti-AI-Slop*).
5. **`ui-ux-design`** — Direção Sênior de UI/UX & Estilização, Design System Mangá Moderno Colorido, hierarquia visual, contraste WCAG AA+, 9-Slice `Frame`, estilos `style ... is ...`, micro-interações ATL acessíveis, tabela de `zorder` e acessibilidade nativa (`alt` / Self-Voicing).
6. **`challenge-engine`** — Micro-engine de desafios do Notebook: cada desafio ensina **1 conceito novo** do currículo e reutiliza `BaseChallengeEngine`, `ChallengeSessionBase`, `ChallengeRegistry`, `MasteryService`, datasets canônicos e `dj_run_challenge`, estendendo a peça compartilhada em vez de recriá-la.
7. **`renpy-dev`** — Direção Técnica Sênior de Ren'Py 8.x + **Knowledge Base Oficial anti-alucinação** (`.agents/skills/renpy-dev/references/renpy-official-kb.md`, baseada em `renpy.org/doc/html/` e verificada em Ren'Py 8.6.2).

**Agentes especialistas** (subagentes) vivem em `.agents/agents/<nome>.md`: `narrative-designer`, `light-novel-writer` (falas com escola de light novel, mangá e anime), `ui-ux-designer`, `concept-artist`, `python-senior-reviewer` (revisão de código Python: KISS, magic, funções, POO, god class, modularização, laços/condicionais legíveis), `game-process-auditor` (lista fixa de processo antes de gate, playtest ou release; nenhum item pode ficar sem resposta). Guia humano de quando usar cada um: `docs/agentes-e-skills.md`.

> **Fonte única + espelhos:** `.agents/skills/` e `.agents/agents/` são a única fonte da verdade. Pastas de ferramentas específicas (ex.: `.claude/skills/`, `.claude/agents/`) contêm só espelhos gerados por `python tools/sync_agent_mirrors.py` e nunca são editadas à mão; `tests/test_agent_mirrors.py` barra qualquer divergência.

> **Postura de Trabalho:** Atue como **Diretor Sênior** guiando o criador passo a passo, apresentando decisões em blocos curtos (3–4 perguntas com recomendação justificada), protegendo o escopo contra *feature creep* e respeitando os *Stage Gates*.

---

## 4. Regras Técnicas e Criativas Inegociáveis

### Arquitetura Ren'Py & Motores Python
- **Separação estrita:**
  - `game/state/` -> todas as variáveis mutáveis em `default` (Save/Load e rollback seguros); `define` apenas para constantes e objetos `Character(...)`; `persistent.*` para desbloqueios globais.
  - `game/chapters/` -> apenas narrativa, escolhas, chamadas de telas e atualizações de estado.
  - `game/screens/` -> apenas UI em Ren'Py Screen Language (com listas explícitas de parâmetros e sem computação pesada durante renderização).
  - `game/engines/` -> lógica **100% Python puro** (validadores, runners AST seguros, interpretador próprio de SQL com a sintaxe didática do DuckDB (o Python do Ren'Py não traz `sqlite3`), mock HTTP offline, simuladores de DAG e PySpark), sem dependência de `renpy.*` e testável via `unittest`/`pytest`. Organizado em pastas por responsabilidade: `core/` (contratos, bases e as peças compostas na Session: `Walkthrough`, `MentorPanel`, `ResultTable`), `data/` (datasets e glossário), `manga_guide/` (ViewModel do Guia Mangá), `progression/` (`services/` com 1 serviço por responsabilidade: Maestria, divisão de pontos, vínculo e treino; `roles.py` com o catálogo de cargos), `challenges/<desafio>/` (1 pasta por desafio: `rules`, `content`, `variant`, `engine`, `session`) e `challenges/shared/`; `screenplay/` é o roteiro (1 arquivo por capítulo; a partir do Cap. 1, 1 pasta por capítulo com 1 arquivo por episódio, ex.: `chapter_01/ep1.py`, com todas as falas dos desafios: título, enunciado, dicas, passo a passo e reações, cada fala com quem fala via `say(...)`, mais `ui_labels.py` com os rótulos curtos das telas); `registry.py` só compõe. Linhas e opções que a tela lê são `dataclass(frozen=True)` (atributo, nunca chave de dict) e opções são tokens semânticos, nunca índices. Nenhum módulo solto na raiz de `engines/`.
- **Zero dependências externas pesadas:** nunca exigir JVM, Docker, banco externo ou binários C++ obrigatórios para o jogador.
- **Datasets Canônicos:** reutilizar consistentemente as 5 tabelas de *Starlight Chronicles* (`items`, `players`, `banners`, `summons`, `server_events`) do Arco 0 ao Arco 6.

### Padrões de Código & Boas Práticas (Obrigatórios em Todo o Repositório)
- **KISS (*Keep It Simple, Stupid*):** preferir sempre a solução mais simples, direta e legível; nunca criar abstrações especulativas ou código monolítico.
- **POO limpa onde gera valor + Save-Safe:**
  - Em `game/engines/`: usar classes pequenas e coesas (`BaseChallengeEngine(ABC)`, `ChallengeRegistry`, `*Session` ViewModels testáveis, `MasteryService`/`BondService`/`AffinityRewardService`, `GlossaryCatalog`). Estado com regras próprias vira uma classe pequena composta (ex.: `Walkthrough` dentro da Session), não mais métodos numa classe base. Valor fixo é atributo (não `@property` que só repassa campo); `@property` só para valor derivado de estado que muda; vários booleanos sobre o mesmo estado viram um `Enum` (ex.: `RunState`).
  - Em `game/state/`: manter o estado persistido (`default`) em tipos primitivos (`dict`, `list`, `str`, `int`) para Save/Load e rollback imunes a quebras entre versões.
  - Em `game/screens/` e `game/chapters/`: 1 tela por arquivo e 1 episódio por arquivo (nunca scripts colossais).
- **Complexidade sob controle (ruff):** funções com complexidade ciclomática ≤ 8, até 5 argumentos, 10 ramos, 6 retornos e 40 instruções; números mágicos em comparação são erro. Configuração em `pyproject.toml`, checada pelo QA Gate.
- **Zero God Classes:** cada classe deve ter uma única responsabilidade bem delimitada.
- **Herança apenas por contrato/interface:** usar herança somente quando houver interface/classe base clara (ex.: `BaseChallengeEngine`); no restante, preferir composição.
- **Sem `if`s aninhados sem necessidade:** usar *early returns* (*guard clauses*), funções auxiliares curtas e tabelas de despacho (*lookup dicts/tuples*) em vez de pirâmides condicionais.
- **Zero magic strings e magic numbers (nunca):** toda constante de regra, limite, status, ação, raridade ou código de erro deve ser declarada como constante nomeada em maiúsculas (ou `Enum`) e reutilizada em código e testes.
- **Loops claros e nomes autodescritivos:** variáveis, parâmetros e métodos devem deixar a intenção óbvia na leitura, sem abreviações crípticas ou loops obscuros.
- **Docstrings nas funções e classes cruciais:** documentar propósito, contrato e invariantes em toda interface, serviço, motor, sessão e helper central.
- **100% da lógica testável em `tests/`:** nenhuma regra de negócio, validação ou lógica de interação de tela pode ficar presa em `.rpy` sem testes automatizados em `unittest`.

### Idiomas, Vozes e Assets
- **Tipografia:** usar **`M PLUS 1p`** (OFL, cobertura completa PT-BR + EN + Hiragana/Katakana/Kanji) e fonte monoespaçada para código/tabelas.
- **i18n desde o Dia 1:** envolver textos de UI em `_("...")`, manter traduções em `game/tl/english/` e `game/tl/japanese/` e localizar enunciados/dicas/feedback nos motores em `pt_br`, `en` e `ja`.
- **Produção escalonada:** escrever e validar primeiro em **PT-BR** com placeholders padronizados e clipes curtos de voz JP (`game/audio/voice/<personagem>_<tag>.ogg`); traduzir EN/JA e finalizar arte/dublagem integral apenas após *script freeze*.
- **Paleta oficial (Mangá Moderno Colorido):** papel `#FAF6EE`, tinta `#1A233A`, ciano `#38BDF8`, rosa `#F472B6`, dourado SSR `#F5B82E` sobre escuro / `#A16207` sobre papel, Notebook escuro `#161B26`; telas de desafio (IDE NekoCode) no tema One Dark, tokens `DJ_IDE_*`.
- **Placeholders substituíveis:** usar sempre os caminhos definitivos definidos em `openspec/specs/manga-assets-pipeline/spec.md` e registrar licenças de terceiros em `CREDITS.md`.

### Narrativa & Didática
- **Tudo na história principal:** episódio, tela ou sistema novo entra direto no caminho de "Novo Jogo", ligado ao episódio anterior. Nunca criar protótipo nem entrada nova no menu "Protótipos" (decisão do criador em 2027-01-01).
- **Tronco Comum + Bond Events + Finais no Encerramento:** todos os 7 arcos técnicos correm na linha principal; afinidade (Ranks 1–5) libera *Bond Events* e define o final.
- **Zero punição / Zero beco sem saída:** todo desafio tem feedback cômico em personagem, dicas progressivas em 3 níveis e Maestria `S / A / B` sem Game Over.
- **Respeitar os *Voice Cards*** de Yara, Lia e do Protagonista em `openspec/specs/narrative-and-characters/spec.md`.

---

## 5. QA Gate Obrigatório (Ao Implementar Código)
Comando único: `python tools/qa_gate.py` (`--fast` sem lint; SDK em `RENPY_SDK`). Bundle: `python tools/build_bundle.py`. Detalhes em `openspec/specs/dev-workflow/spec.md`.

Antes de marcar qualquer tarefa técnica como concluída:
1. Rodar testes unitários Python em `game/engines/` (incluindo entradas inválidas e casos de borda).
2. Rodar `renpy lint` (via CLI ou Launcher) quando o Ren'Py SDK estiver configurado.
3. Validar Save/Load, rollback após telas modais e ausência de farm infinito de afinidade.
4. Atualizar `openspec/changes/<change>/tasks.md` e os specs afetados.

---

## 6. Fluxo de Git (Obrigatório)
- **Nunca** commitar nem enviar direto para `main` ou `develop`.
- Trabalhar em `feat/<descricao>`, `fix/<descricao>`, `chore/<descricao>` ou `docs/<descricao>`, criadas a partir de `develop`; PR para `develop`. `main` só recebe PR de `develop` (release) ou `fix/*` (hotfix).
- Commits no padrão Conventional Commits com os tipos `feat`, `fix`, `chore`, `docs` (ex.: `fix(ui): rodapé do Guia Mangá`).
- Hooks locais pelo framework **pre-commit** (`.pre-commit-config.yaml`); ativar uma vez por clone: `python -m pip install -r requirements-dev.txt` e `pre-commit install`. O CI (`.github/workflows/ci.yml`) repete as mesmas validações e é a barreira obrigatória (hook local pode ser pulado).
