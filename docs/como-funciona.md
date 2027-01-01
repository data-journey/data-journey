# Como o projeto funciona

Data Journey é uma Visual Novel em **Ren'Py 8.x** em que o jogador aprende Engenharia de Dados resolvendo
desafios de código no "Notebook do Estagiário", entre cenas com as mentoras Yara e Lia.

## As 4 camadas

```
game/
  chapters/   a história: cenas, falas, escolhas e chamadas de desafio (.rpy)
  screens/    a interface: 1 tela por arquivo (.rpy, Screen Language)
  state/      o que vai no save: variáveis `default`, constantes `define`, `persistent`
  engines/    a lógica: Python puro, sem `renpy.*`, testada com unittest
```

Cada camada só conversa com a de baixo:

```
chapters ──call──▶ screens ──usa──▶ Session (engines) ──usa──▶ Engine (engines)
    │                                                               │
    └────────── grava resultado em ──▶ state ◀── regras de progression
```

- **chapters** nunca calculam nada. Chamam `call dj_run_challenge(...)` e mudam o estado (`add_affinity`).
- **screens** nunca decidem regra. Mostram o que a Session expõe e chamam métodos dela com `DJInvoke(...)`.
- **engines** não sabem que o Ren'Py existe. Por isso rodam e são testados fora do jogo.
- **state** guarda só tipos simples (`dict`, `list`, `str`, `int`), para o save não quebrar entre versões.

## Dentro de `game/engines/`

```
core/          contratos (ChallengeDefinition, ChallengeResult), BaseChallengeEngine,
               ChallengeSessionBase, Walkthrough, mentoras e expressões
data/          os 5 datasets canônicos de Starlight Chronicles + glossário do Caderno
progression/   services/ (mastery, rewards, bond, training) + roles.py (cargos)
story/         peças da conversa entre os desafios (roda de perguntas, chat, tempo livre, mapa, resumo, episódios e páginas de save)
challenges/    1 pasta por tipo de desafio (rules → content → variant → engine → session)
               + shared/ (peças comuns) + training_extras/ (desafios só do modo treino)
screenplay/    o roteiro: todas as falas dos desafios (Cap. 0 num arquivo; do Cap. 1 em diante, 1 arquivo por episódio)
registry.py    o catálogo: registra cada desafio e diz qual tela abre cada modo
```

Detalhes em [micro-engine.md](micro-engine.md) e [roteiro.md](roteiro.md).

## Uma partida, do começo ao fim

1. `label start` (`game/script.rpy`) pula para o capítulo.
2. O capítulo (`game/chapters/ch00_prologue.rpy`) roda cenas e escolhas. Escolhas dão afinidade com `add_affinity`.
3. Antes do desafio, `call dj_run_manga_panel(note_id)` mostra a teoria (painel Guia Mangá) e registra a nota no Caderno.
4. `call dj_run_challenge(challenge_id, mentor_id)` (`game/screens/dj_screen_bridge.rpy`):
   - abre a tela certa para o modo do desafio (`screen_for_challenge`);
   - o jogador testa, pede dicas e entrega;
   - o resultado vira Rank S/A/B e pontos de afinidade (`record_challenge_completion`);
   - um checkpoint e `block_rollback` impedem voltar e refazer com dicas zeradas.
5. Ao fim, `complete_prologue()` libera o menu Desafios e entrega os pontos de treino pendentes; depois, `call screen chapter_end_card(...)` mostra o resumo e o teaser do próximo capítulo.

**Modo treino:** o menu "Desafios" (`dj_training_menu`) roda qualquer desafio fora da história
(`dj_training_run`). Ele grava em `persistent`, e os pontos entram em cada save uma vez só,
depois que ele termina o Prólogo (Novo Jogo sempre começa com afinidade 0).

## Regras do jogo que o código garante

- **Sem Game Over:** todo erro tem uma reação da mentora, 3 dicas e, depois da dica 3 mais um teste errado,
  o passo a passo da Lia.
- **Maestria:** sem dica = S, dica 1–2 = A, dica 3 = B. Muitos testes errados sem dica também viram A,
  para barrar tentativa e erro às cegas.
- **Sem farm:** repetir um desafio só paga a diferença até o teto do melhor rank já obtido.

## Idiomas

- Base em **PT-BR**, com **EN** e **JA** ao lado.
- Falas de desafio: as 3 versões ficam juntas no roteiro (`screenplay/`).
- Interface: `_("...")` na tela, com as traduções em `game/tl/english/` e `game/tl/japanese/`.
- Código, variáveis e tokens de saída: sempre em inglês simples.

## Antes de commitar

Peça uma revisão ao agente `python-senior-reviewer` (ver [agentes-e-skills.md](agentes-e-skills.md)) e rode:

```
python tools/qa_gate.py         # completo: OpenSpec, ruff, testes e renpy lint
python tools/qa_gate.py --fast  # sem o renpy lint
python -m unittest discover -s tests
python tools/ui_snapshots.py    # fotografa as telas nos 3 idiomas (à mão, antes de um Stage Gate)
python tools/autopilot.py       # joga do 2.1 ao fim em 3 percursos, sem janela (--start ch01_ep1 começa antes)
```

- Branch `feat|fix|chore|docs/<descricao>` a partir de `develop`, PR para `develop`, nunca commit direto em
  `main`/`develop`.
- Commits em Conventional Commits.
- Toda decisão aprovada vai para o `openspec/` no mesmo commit (Doc-Sync).
