# Criar um capítulo

Um capítulo é uma semana da história, com 5 a 9 episódios de 15 a 25 minutos (o Cap. 0 tem um só). Cada episódio tem
cenas com escolhas, 2 desafios no Notebook, cada um com 1 conceito novo explicado num painel Guia Mangá, e um gancho.
O modelo é o Capítulo 0 (`game/chapters/ch00_prologue.rpy`).

## 0. Antes de escrever: decidir no OpenSpec

Abra uma mudança em `openspec/changes/<add-chNN-...>/` com `proposal.md`, `tasks.md` e os specs:

- **Conceito novo** do currículo (`openspec/specs/learning-curriculum/spec.md`): 1 conceito por desafio.
- **Beat sheet:** batidas, 5 a 7 escolhas de resposta e 2 rodas de perguntas por episódio
  (`openspec/specs/story-script/spec.md`), onde entram os desafios e as pontes entre eles
  (`openspec/specs/chapter-gameplay-loop/`, `narrative-and-characters/`).
- **Afinidade:** quanto cada escolha paga, sem farm (`progression-and-affinity/`).

Só depois de aprovado começa o código. As skills `narrative-design`, `level-design` e `challenge-engine`
têm os critérios de revisão.

## 1. O arquivo do capítulo

`game/chapters/chNN_<nome>.rpy`, 1 episódio por arquivo. Esqueleto:

```renpy
## Capítulo N — <título>
## Specs: openspec/changes/<mudanca>/specs/...

define CHNN_CHALLENGE_ID = "chNN_meu_desafio"   # mesmo id do content.py
define CHNN_NOTE = "nota_do_conceito"           # id da nota no glossário
define CHNN_TITLE = _("Título do Capítulo")

label chNN_nome:
    $ show_vn_hud = True
    $ current_chapter_label = _("CAP. N • <LOCAL>")
    scene bg <cenario> with dissolve

    ## BATIDA 1 — ...
    yara "Fala curta, 1–3 linhas."

    menu:
        "Opção A":
            $ add_affinity(CHNN_MENTOR_YARA, 2)
        "Opção B":
            $ add_affinity(CHNN_MENTOR_LIA, 2)

    ## BATIDA 2 — Teoria
    call dj_run_manga_panel(CHNN_NOTE) from after_<id_da_nota>

    ## BATIDA 3 — Desafio
    call dj_run_challenge(CHNN_CHALLENGE_ID, CHNN_MENTOR_YARA) from after_<id_do_desafio>

    ## BATIDA 4 — Reação + fechamento
    $ renpy.checkpoint()
    call screen chapter_end_card(CHNN_TITLE, (CHNN_CHALLENGE_ID,), _("Teaser do próximo"))
```

Do Cap. 1 em diante, todo episódio começa pelo cartão de abertura, que também faz o save automático dele:

```renpy
label ch01_ep3:
    call dj_run_episode_opening("ch01_ep3") from after_ch01_ep3
    scene bg <cenario> with dissolve
```

O número, a semana, o dia e o título ficam em `game/engines/screenplay/episodes.py`. No fim do episódio, `jump` para o
próximo. O card final recebe como último argumento o label do capítulo seguinte: o botão "Continuar" só aparece se esse
label existir.

Troque o `jump` por `jump expression dj_next_episode_label("ch01_ep4")`: sem o próximo episódio no jogo, ele mostra o aviso
de fim em vez de travar. Modelo de episódio completo: `game/chapters/ch01_ep1.rpy`.

Código dentro de fala vai entre crases e sai em fonte mono: `lia "Com `print`!"`. O Ren'Py junta espaços seguidos; para
mostrar todos, escreva cada um como `\ `.

Manhã no mapa, antes do cartão de abertura (o 1º argumento só dá o dia que aparece no alto):

```renpy
label ch01_ep3:
    call dj_run_city_morning("ch01_ep3", "ch01_cafe_tuesday") from after_ch01_ep3_morning
    call dj_run_episode_opening("ch01_ep3") from after_ch01_ep3
```

O label do café mostra a cena e termina em `return`. Texto de celular, papel ou tela na cena usa `on_screen "..."`,
na fonte de código; símbolo que ela não tem vai em `{font=[gui.text_font]}♥{/font}`.

Todo episódio novo precisa das 2 linhas do resumo "Onde eu parei", em `game/engines/screenplay/recaps.py`: o que já
tinha acontecido e o que ele quer agora. Um teste falha se faltar.

Conversa no NekoSlack (a cena continua ao lado da janela, então quem fala em voz alta fica `at left`):

```renpy
    $ dj_open_chat("general")                     # canal, ou o id de uma pessoa para mensagem direta
    chat_bento "Temos gente nova! 🎉"
    menu:                                         # com o chat aberto, as opções são respostas
        "Obrigado! Feliz de estar aqui!":
            chat_bento "A gente também! 💛"
        "Virar o celular pra baixo." (is_action=True):   # o que ele faz, em vez de escrever
            "A tela encosta na madeira."
    $ dj_close_chat()
```

Canais, pessoas e `chat_<nome>` ficam em `game/screens/dj_nekoslack.rpy`. Emoji só ali e só da lista fechada.

Tempo livre (2 cartões, 1 escolha por episódio) e Bond Event:

```renpy
define ch01_ep4_places = (
    FreeTimePlace(_("Sala de servidores"), "yara", "ch01_ep4_servers"),
    FreeTimePlace(_("Copa"), "lia", "ch01_ep4_pantry"),
)

    call dj_spend_free_time(_("O fim do expediente"), "ch01_ep4_places") from after_ch01_ep4_free_time
    # ... resto do episódio ...
    call dj_play_bond_event from after_ch01_ep4_bond    # última linha antes do jump; não faz nada sem convite aceito
```

A `★` aparece sozinha quando o evento está na fila, o episódio já permite (`BOND_INVITE_EPISODES`, em
`game/engines/story/free_time.py`) e os 2 labels existem, em `game/chapters/bond_lia_1.rpy`: `lia_bond_1` (a cena) e `lia_bond_1_invite` (o convite, que
termina em `return True` ou `return False`). Episódio que termina de dia, ou numa noite já ocupada (o 2.8), entra em
`NO_INVITE_EPISODES`. A aba Vínculos do Caderno usa as mesmas regras (`bond_event_status`) para dizer o que falta.

Roda de perguntas (o jogador pergunta quanto quiser e sai quando quiser):

```renpy
define chNN_lia_wheel = QuestionWheel(
    Question("python", _("O que é Python?"), "chNN_q_python", opens=("answers",)),
    Question("answers", _("E ele responde como?"), "chNN_q_answers"),
)

    show lia neutral at left
    call dj_ask_questions("chNN_lia_wheel", _("Vamos digitar")) from after_chNN_lia_wheel

label chNN_q_python:
    lia "É dar ordem pro computador por escrito!"
    return
```

Regras do `.rpy` de capítulo:
- Só narrativa, escolhas, chamadas de tela e atualização de estado. Conta e regra vão para `game/engines/`.
- Valores fixos viram `define` com nome em MAIÚSCULAS, nunca soltos no meio da cena.
- Variável nova que precisa ir no save vira `default` em `game/state/player_state.rpy`.
- Expressões: `show yara smug at left`. Voz curta: `$ play_voice_tag(CHNN_MENTOR_LIA, "explain")`.
- Para reagir ao desempenho, use o que o desafio deixou: `last_challenge_rank`, `last_challenge_failed_attempts`
  ou `combine_chapter_mastery((ID1, ID2, ID3))` para o rank do capítulo.

- O card final mostra 1 linha por desafio: dê um nome curto a cada um em `CHALLENGE_SHORT_NAMES`
  (`game/engines/screenplay/ui_labels.py`); sem ele, aparece o título completo.

- Para o log de tempo do playtest, abra o capítulo com `$ dj_playtest.start_chapter(CHNN_BEAT_...)`, marque cada
  batida com `start_beat(...)` e termine com `finish_chapter()`. No build empacotado essas chamadas não fazem nada.

## 2. Ligar ao fluxo

- O primeiro capítulo entra por `label start` (`game/script.rpy`).
- Os seguintes entram com `jump chNN_nome` no fim do anterior, depois do `chapter_end_card`.

## 3. Os desafios do capítulo

Para cada desafio:

1. **Falas:** crie `game/engines/screenplay/chapter_NN.py` com uma `ChallengeLines` por desafio
   (ver [roteiro.md](roteiro.md)).
2. **Motor:** reaproveite um tipo existente com uma variante, ou crie um tipo novo
   (receitas A e B em [micro-engine.md](micro-engine.md)).
3. **Registro:** `registry.register(...)` em `game/engines/registry.py`.
4. **Sequência:** em uma trilha de desafios, preencha `sequence_index` e `sequence_total` na
   `ChallengeDefinition` para a tela mostrar "Desafio 2/3".
5. **Quem ganha pontos:** `reward_mentors=(...)`. Use `awards_affinity=False` nos desafios que não pagam
   afinidade (no Cap. 0 só o primeiro paga).

## 4. Teoria: painel Guia Mangá e Caderno

O conceito do capítulo entra no glossário com um `note_id`: o id vai em `game/engines/data/glossary_model.py`, o verbete (com os 4 painéis do Guia Mangá, cada um com um `alt` que descreve o desenho nos 3 idiomas) num arquivo por capítulo, `game/engines/data/glossary_ch<NN>.py`, e a tupla `CH<NN>_ENTRIES` entra no catálogo padrão de `game/engines/data/glossary.py`.
O `from after_<id>` é obrigatório: sem ele, saves de uma versão quebram na seguinte (`tests/test_save_labels.py`).

`call dj_run_manga_panel(note_id)` mostra o painel e libera a nota no Caderno do jogador.

## 5. Textos e idiomas

- Diálogo da história: escrito em PT-BR no `.rpy`. A tradução vai para `game/tl/` depois do *script freeze*.
- Interface nova: `_("...")` + entradas em `game/tl/english/common.rpy` e `game/tl/japanese/common.rpy`.
- Falas de desafio: já nascem com os 3 idiomas no roteiro.

## 6. Arte e som

Use os caminhos definitivos de `openspec/specs/manga-assets-pipeline/spec.md`, mesmo com placeholder:
- cenário em `bg <nome>`;
- sprites `yara <expressão>` / `lia <expressão>`;
- voz em `game/audio/voice/<personagem>_<tag>.ogg`;
- música com `$ dj_play_bgm(DJ_BGM_OFFICE)` e efeito com `$ dj_play_sfx(DJ_SFX_ALERT)`: caminhos em `game/sound.rpy`.
  De madrugada, use `DJ_BGM_NIGHT`; chuva em loop, `$ dj_play_ambience(DJ_AMBIENCE_RAIN)` e, no fim da cena, `$ dj_stop_ambience()`.
  Os desafios já trocam a música sozinhos. Som novo: acrescente as notas em `tools/make_sfx.py` e rode o arquivo.
  As músicas são provisórias (`tools/make_bgm.py`): para trocar, ponha outro `.ogg` no mesmo caminho e atualize o `CREDITS.md`.

Licença de terceiros vai para o `CREDITS.md`; o QA Gate reprova áudio que não esteja lá.

## 7. Checklist de entrega

- [ ] Beat sheet e decisões no OpenSpec (Doc-Sync), `tasks.md` atualizado
- [ ] Desafios com teste em `tests/` (caminho certo, cada erro, rascunho inicial)
- [ ] `python tools/qa_gate.py` aprovado (inclui `renpy lint`)
- [ ] Jogado do começo ao fim: Save/Load no meio, rollback depois de cada tela, rejogar um desafio sem
      ganhar pontos de novo
- [ ] Revisão de narrativa (Voice Cards e Anti-AI-Slop) pelo agente `narrative-designer`
