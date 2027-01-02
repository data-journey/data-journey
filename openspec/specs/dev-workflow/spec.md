# Especificação: Fluxo de Desenvolvimento, QA Gate, Git e Bundle

## Propósito
Garantir por máquina que o fluxo de game dev (regras do `AGENTS.md`, Doc-Sync, Stage Gates, git e build) é respeitado, localmente e no CI, com as **mesmas** ferramentas em `tools/`. Decisão do criador em 22/12/2026.

## Requisitos

### Requirement: QA Gate num comando só
`python tools/qa_gate.py` DEVE rodar, em ordem: espelhos `.claude/` x `.agents/`, regras de arquitetura (`tools/repo_rules.py`), tradução EN/JA (`tools/translation_check.py`), OpenSpec + Stage Gates (`tools/openspec_check.py`), processo de game dev (`tools/process_check.py`), **ruff** (lint + complexidade), `unittest` e `renpy lint` (SDK por `--sdk`, pela variável `RENPY_SDK` ou pelo `env.RENPY_SDK` de `.claude/settings.local.json`, nessa ordem; sem SDK o lint é **pulado**, nunca aprovado). `--fast` pula só o lint.

Regras de arquitetura verificadas: `default` de store só em `game/state/`; cor hex só em `game/gui.rpy`; no máximo 1 `screen` por arquivo em `game/screens/`; motores sem `import renpy`; todo módulo de `game/engines/` importado por algum teste; tela `modal` com `key "game_menu"` e sem `K_ESCAPE`; painel do Guia Mangá até 700 KB; tela que o jogador abre com print em `tools/ui_snapshot_probe.rpy`; pasta ou arquivo de desenvolvimento da raiz fora do pacote.

Processo verificado: toda linha do MoSCoW tem situação, e "Entregue" cita um caminho que existe; Must/Should pendente aparece como **aviso** em todo QA Gate; todo risco tem dono e momento de checagem; a lista do agente `game-process-auditor` cobre as 12 áreas. O relatório do agente só vale depois de `python tools/process_check.py --report <arquivo>` responder "completo".

Os testes incluem contraste (`tests/test_contrast.py`) e glifos por fonte (`tests/test_glyph_coverage.py`, com `fonttools`; sem ele, a parte das fontes é pulada e o gate avisa).

**Revisão visual:** `python tools/ui_snapshots.py` roda à mão antes de cada Stage Gate (fora do CI): fotografa as telas do Cap. 0 por estado, nos 3 idiomas, em `ui-snapshots/` (fora do git), sem tocar nos saves do jogador. `python tools/autopilot.py [--start ch02_ep1]` joga os episódios sem pessoa e sem janela, em 3 percursos ao mesmo tempo, até o fim do conteúdo, e grava as falas e fotos em `ui-snapshots/percursos/`. As capturas abrem janela: com a tela apagada ou bloqueada elas travam (visto em 2027-01-01); nesse caso, rodar com `SDL_VIDEODRIVER=dummy RENPY_RENDERER=sw` na frente. Não rodar junto com o QA Gate: em 2026-12-25 as duas execuções simultâneas estouraram o tempo das capturas.

Ruff (`pyproject.toml`, versão fixada em `requirements-dev.txt`, alvo Python 3.12 do Ren'Py 8.6) cobre `game/engines/`, `tools/` e `tests/` com: pycodestyle, pyflakes, ordem de imports, bugbear, nomes PEP 8, pyupgrade, simplificações, **complexidade ciclomática ≤ 8** (mccabe) e limites pylint (≤ 5 argumentos, ≤ 10 ramos, ≤ 6 retornos, ≤ 40 instruções por função) e **números mágicos em comparações** (`PLR2004`, liberado só em `tests/`). Linhas até 120 colunas; ruff sem instalação reprova o gate.

Tradução: texto de UI (`_()` fora de `game/chapters/`) sem EN/JA = **erro**; texto de roteiro = **aviso** até o *script freeze*.

#### Scenario: Cor solta numa tela
- **GIVEN** alguém escreve `color "#FF0000"` em `game/screens/vn_hud.rpy`
- **WHEN** roda o QA Gate (ou tenta commitar)
- **THEN** o gate reprova apontando arquivo e linha, pedindo uma constante `DJ_*`.

### Requirement: Stage Gate com evidência
Toda mudança ativa DEVE ter `gate.md` com `**Fase atual:** N` (1–6, ciclo da skill `game-design-gdd`) e critérios em checkbox. Critério marcado exige "evidência:" preenchida, e caminhos citados em crase precisam existir. Com o Fechamento do `tasks.md` iniciado ou a mudança arquivada, todos os critérios precisam estar marcados. Nenhuma tarefa de "Fechamento" é marcada com tarefa aberta antes dela (seções "Backlog" ficam de fora). Sem `gate.md`, o QA Gate reprova. O Gate 3A inteiro é registrado em `openspec/changes/fix-ch00-gate-3a/gate.md`; as outras mudanças do Cap. 0 apontam para ele.

### Requirement: Política de git
- Branches protegidas: `main` e `develop`, sem commit nem push direto.
- Branches de trabalho: `feat/<descricao>`, `fix/<descricao>`, `chore/<descricao>`, `docs/<descricao>` (minúsculas, kebab-case), criadas a partir de `develop`.
- PR de trabalho mira `develop`; `main` só recebe PR de `develop` (release) ou de `fix/*` (hotfix).
- Limpeza automática: ao fazer merge de um PR em `develop`, `.github/workflows/delete-merged-branch.yml` apaga automaticamente a branch de origem do repositório (ignora PR fechado sem merge, forks e branches protegidas).
- Commits e títulos de PR: Conventional Commits só com `feat`, `fix`, `chore`, `docs` (escopo opcional, `!` para quebra), checados pelo hook pronto `conventional-pre-commit`.
- Fonte única: `.pre-commit-config.yaml` (tipos de commit e hooks) + `tools/git_policy.py` (nome de branch, origem/destino do PR, push protegido: regras sem hook pronto). Um teste garante que os tipos dos dois são iguais.

#### Scenario: Commit direto na main
- **GIVEN** o desenvolvedor está em `main`
- **WHEN** tenta commitar ou enviar a branch
- **THEN** o hook local bloqueia e orienta a criar `feat/<descricao>` a partir de `develop`
- **AND** a proteção de branch do GitHub também recusa o envio.

### Requirement: Onde a validação roda
- **Hooks de git** pelo framework pre-commit (`.pre-commit-config.yaml`, ativar com `pre-commit install`): no commit, `no-commit-to-branch` (main/develop), checagem de YAML/JSON/TOML e conflitos, `ruff-check`, nome da branch e `qa_gate --fast`; no `commit-msg`, `conventional-pre-commit`; no `pre-push`, bloqueio de `main`/`develop`.
- **CI é obrigatório** para as regras de git: hook local pode ser pulado com `--no-verify` ou nem estar instalado; o CI roda os mesmos hooks, valida branch, origem/destino e título do PR e cada mensagem de commit, e a proteção de branch do GitHub exige o CI verde.
- **Hook do Claude Code** em `.claude/settings.json` (`tools/claude_commit_gate.py`): antes de commit feito por agentes roda o `qa_gate` (completo se `RENPY_SDK` estiver em `.claude/settings.local.json`) e bloqueia envio para branches protegidas.
- **CI** em `.github/workflows/ci.yml`: hooks do pre-commit em todos os arquivos + política de git (branch, origem/destino do PR, título e commits) → QA Gate completo com `renpy lint` (SDK baixado e em cache) → bundle → release (só em tag `v*`) → envio ao itch.io.

### Requirement: Bundle distribuível
`python tools/build_bundle.py [--package pc|win|linux|mac|market]` DEVE rodar o QA Gate completo e então `renpy launcher distribute` para `dist/`. No CI, o bundle (`pc` e `mac`) é gerado em push para `main`/`develop`, tags `v*` ou disparo manual, e publicado como artefato por 14 dias.

**Título do PR de release:** num PR `develop` → `main` com título fora do padrão (o GitHub sugere `Develop`), o CI troca o título para `chore(release): v<config.version>` antes de validar.

**Release por tag:** uma tag `v<config.version>` (ex.: `v0.1.0-alpha`) num commit da `main` gera os pacotes `pc` (Windows + Linux, com o `.exe`) e `mac` e publica uma *GitHub Release* com os zips e notas geradas a partir dos PRs. O CI recusa a tag se ela não estiver na `main` ou se for diferente de `config.version` em `game/options.rpy`; versões com sufixo (`-alpha`, `-beta`, `-rc`) saem como pré-release. Arquivos de desenvolvimento (`openspec/`, `.agents/`, `.claude/`, `tests/`, `tools/`, `docs/`, `ui-snapshots/`, logs da raiz, `AGENTS.md`, `CLAUDE.md`, `dist/`) ficam fora do bundle via `build.classify` em `game/options.rpy`.

**Saves entre versões:** a pasta `old-game/` guarda, no git, os `.rpyc` da última versão. O Ren'Py os usa ao compilar para manter os identificadores das falas; sem eles, um save antigo abre antes do ponto em que foi feito. Antes de cada tag de release, rodar, de dentro da pasta do SDK, `./renpy.sh launcher update_old_game <caminho completo do projeto>` e commitar `old-game/` na `develop`, por PR. A pasta não vai no pacote do jogador.

**Trava do itch.io (`G3A-P1`):** tag de teste (`-alpha`, `-beta`, `-rc`) é enviada sempre (decisão do criador em 2026-12-31); por isso ela só é criada quando a regra de `openspec/changes/plan-python-chapters/gate.md` permitir. `tools/build_bundle.py` avisa quando `config.version` já tem tag. Tag sem sufixo é a versão final: antes de enviar, o job `itch` roda `python tools/openspec_check.py --gate-closed bootstrap-chapter-0-prototype`. Com o Gate 3B aberto (ou `gate.md` ausente/inválido) o envio é pulado com aviso no log e só a GitHub Release sai.

**Envio ao itch.io:** depois da release, se a trava acima permitir, o job `itch` envia os mesmos zips com o `butler` para `samuel-aka-viana/data-journey`: `pc` no canal `windows-linux` e `mac` no canal `mac` (o nome do canal faz o itch.io marcar as plataformas), com `--userversion` = `config.version`. Precisa do secret `BUTLER_API_KEY` (chave de API do itch.io) no GitHub; sem ele o job só avisa e não falha. A página do jogo é criada uma vez à mão no itch.io.

#### Scenario: Bundle local
- **GIVEN** `RENPY_SDK` aponta para o Ren'Py 8.6.2 SDK
- **WHEN** roda `python tools/build_bundle.py`
- **THEN** o QA Gate passa e `dist/DataJourney-<versão>-pc.zip` é gerado sem arquivos de desenvolvimento.
