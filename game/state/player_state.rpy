## Estado Mutável Save-Safe, Personagens e Helpers de Progressão
## Contrato oficial: openspec/specs/progression-and-affinity/spec.md

## 0. Constantes de Estado (Zero Magic Strings / Magic Numbers)
init -1 python:
    from engines.progression.player_name import DEFAULT_PLAYER_NAME, MAX_PLAYER_NAME_LENGTH, sanitize_player_name
    from engines.screenplay.episodes import EPISODE_CH00

define DEFAULT_ROLE_ID = "aspirante_zero"
define DEFAULT_CHAPTER_LABEL = _("CAP. 0 • OPEN HOUSE")

## 1. Estado Mutável por Playthrough (default = Save/Load e Rollback seguros)
default player_name = DEFAULT_PLAYER_NAME
default player_role_id = DEFAULT_ROLE_ID
default player_role = "Aspirante Zero"
default current_chapter_label = DEFAULT_CHAPTER_LABEL
default show_vn_hud = False
default known_mentors = []

default affinity_points = {
    "yara": 0,
    "lia": 0,
    "dba": 0,
    "analytics": 0,
}

default completed_bond_events = []
default available_bond_events = []
## Bond Event cujo convite foi aceito hoje; toca no fim do episódio
default dj_bond_tonight = ""
default challenge_mastery = {}
default unlocked_notes = []
## Desafios cujo Cartão de Missão já foi lido (abre sozinho só na 1ª vez). No treino, vale o persistent.
default mission_seen = []
default persistent.dj_mission_seen = []

## Resultado do último desafio concluído (preenchido por `dj_run_challenge`)
default last_challenge_rank = None
default last_challenge_delta = 0
default last_challenge_failed_attempts = 0
default ch00_filter_failed_attempts = 0

## Estado do Capítulo 0 (constantes CH00_* em game/chapters/ch00_prologue.rpy)
default ch00_rank = RANK_B
default ch00_lobby_focus = CH00_LOBBY_POSTER
## Escolhas 2, 3, da Lia e 4: guardadas no save para os próximos capítulos poderem lembrar delas
default ch00_first_impression = None
default ch00_first_rule = None
default ch00_lia_reply = None
default ch00_farewell = None

## Dalva, do café: visitas feitas, a resposta de quarta ("said_yes", "said_no", "dodged") e a página na caderneta
default dalva_visits = 0
default ch01_dalva_rule = ""
default dalva_tab_open = False

## O que ele digitou no primeiro `print` do 1.1 (constantes CH01_PRINT_* em game/chapters/ch01_ep1.rpy)
default ch01_first_print = ""
## Como ele contou ao CEO o número errado no 1.3 (constantes CH01_BAD_NEWS_* em game/chapters/ch01_ep3.rpy); 1.9 e 4.5 lembram
default ch01_bad_news = ""

## O nome que ele deu à primeira função no 1.8 (constantes CH01_FUNCTION_* em game/chapters/ch01_ep8.rpy); 1.9, 2.1 e 7.7 lembram
default ch01_function_name = ""

## Como ele montou o ranking no 2.2 (constantes CH02_METHOD_* em game/chapters/ch02_ep2.rpy); 2.8 e 6.1 lembram
default ch02_method = ""
## O nome que ele deu às 611 no 2.1 (constantes CH02_MISSING_* em game/chapters/ch02_ep1.rpy); 2.5 e 2.9 repetem
default ch02_missing_name = CH02_MISSING_NO_LEVEL
## De quem ele disse que foi a ideia no 2.9 (constantes CH02_CREDIT_* em game/chapters/ch02_ep9.rpy)
default ch02_credit = ""

## Último Guia Mangá ou desafio concluído na história: diz onde um save de versão antiga continua
default dj_last_step = ""

## Episódio atual e código da partida: identificam cada save na lista (game/screens/dj_episode_opening.rpy)
default dj_episode_id = EPISODE_CH00
default dj_run_id = ""

## Perguntas já feitas em cada roda: {nome da roda: [ids]} (game/screens/dj_question_wheel.rpy)
default dj_questions_asked = {}

## Conversa aberta no NekoSlack: canal ou pessoa ("" = fechado) e mensagens (game/screens/dj_nekoslack.rpy)
default dj_chat_channel = ""
default dj_chat_messages = []

## Cena em silêncio de propósito (dj_silence_bgm); o próximo dj_play_bgm desfaz
default dj_bgm_silenced = False
## A cena estava em silêncio quando o desafio abriu
default dj_was_silent = False
## Episódio que vem depois do fim do conteúdo pronto
default dj_waiting_episode = ""
## Música da cena: volta a tocar depois de um desafio e ao carregar um save
default dj_scene_bgm = DJ_BGM_OFFICE

## 2. Estado Persistente entre Playthroughs e Acessibilidade
default persistent.unlocked_endings = set()
## Menu rápido visível (variável padrão das telas do Ren'Py, movida para cá pela regra de estado)
default quick_menu = True
default persistent.show_affinity_toast = True
default persistent.reduce_motion = False
## Última vez que ele jogou, em segundos (game/screens/dj_recap.rpy)
default persistent.dj_last_played = None

## Modo treino ("Desafios" no menu principal) — fora de qualquer save, por isso em persistent.
## Os pontos de treino entram em cada save uma única vez (training_delivered), via sync_training_points.
default persistent.dj_training_unlocked = False
default persistent.dj_training_mastery = {}
default training_delivered = {}
## Este save já terminou o Prólogo? Só então recebe pontos de treino (G3A-D4). Marcado por complete_prologue.
default prologue_completed = False
default dj_training_active = False
## Session do desafio da história em andamento: fica no save para o load não perder rascunho nem zerar dicas.
## Exceção à regra de tipos primitivos; as classes estão fixadas em SAVED_CLASS_MODULES (tests).
default dj_active_session = None
default dj_training_last_rank = None

## 3. Definições Imutáveis de Personagens (define)
define mc = Character("[player_name]", color=DJ_CYAN)
define yara = Character(_("Yara"), color=DJ_PINK)
define lia = Character(_("Lia"), color=DJ_GOLD)
define dalva = Character(_("Dalva"), color=DJ_FAIL)
define narrator = Character(None)
## Texto que aparece num celular, num papel ou numa tela da cena
define on_screen = Character(None, what_font=DJ_MONO_FONT)
## O CEO só aparece como voz, na caixinha de som
define bento = Character(_("Bento"), color=DJ_PASS)
## Comentário de jogador no fórum do Starlight Chronicles
define forum = Character(_("Fórum"), color=DJ_CYAN)

## 4. Metadados Imutáveis das Mentoras (para HUD e Toast)
define MENTOR_DISPLAY_NAMES = {
    "yara": _("Yara"),
    "lia": _("Lia"),
    "dba": _("DBA"),
    "analytics": _("Analytics"),
}

## 5. Transformações Expressivas (ATL)
transform hop:
    yoffset 0
    easein 0.08 yoffset (0 if persistent.reduce_motion else -22)
    easeout 0.08 yoffset 0

transform dj_mini_portrait:
    zoom 0.17

## Rosto e ombros, para molduras pequenas (Cartão de Missão)
transform dj_bust_portrait:
    crop (145, 0, 360, 460)
    zoom 0.24

## Do peito para cima, para o cartão do tempo livre
transform dj_card_portrait:
    crop (50, 60, 613, 400)
    zoom 0.75

transform dj_toast_slide:
    on show:
        xoffset 80
        alpha 0.0
        easeout 0.22 xoffset 0 alpha 1.0
    on hide:
        easein 0.20 xoffset 80 alpha 0.0

transform dj_toast_fade:
    on show:
        alpha 0.0
        linear 0.22 alpha 1.0
    on hide:
        linear 0.20 alpha 0.0

transform dj_mentor_shake:
    xoffset 0
    linear 0.04 xoffset -10
    linear 0.04 xoffset 10
    linear 0.04 xoffset -8
    linear 0.04 xoffset 8
    linear 0.04 xoffset 0

transform dj_row_static:
    xoffset 0
    yoffset 0
    alpha 1.0

transform dj_row_pass(delay=0.0, run_id=0):
    alpha 0.25
    xoffset -18
    pause delay
    parallel:
        easeout 0.16 xoffset 0
    parallel:
        linear 0.16 alpha 1.0

transform dj_row_fail(delay=0.0, run_id=0):
    xoffset 0
    pause delay
    linear 0.04 xoffset -8
    linear 0.04 xoffset 8
    linear 0.04 xoffset -5
    linear 0.04 xoffset 5
    linear 0.04 xoffset 0

transform dj_row_ssr_trash(delay=0.0, run_id=0):
    xoffset 0
    yoffset 0
    pause delay
    easein 0.08 yoffset 14 xoffset -8
    linear 0.05 xoffset 8
    linear 0.05 xoffset -6
    easeout 0.12 yoffset 0 xoffset 0

## 6. Funções Auxiliares Conectadas aos Motores Python Puros
init python:
    from engines.core.contracts import normalize_language, read_failed_attempts, read_max_hint_tier
    from engines.data.glossary import DEFAULT_GLOSSARY
    from engines.data.glossary_model import NOTE_ALGO_IF_ELSE
    from engines.manga_guide.deck_session import MangaDeckSession
    from engines.progression.services.bond import DEFAULT_BOND, FIRST_UNLOCKABLE_BOND_RANK
    from engines.progression.services.mastery import DEFAULT_MASTERY, KEY_AFFINITY_AWARDED, KEY_RANK, RANK_A, RANK_B, RANK_S, combine_mastery_ranks
    from engines.progression.roles import get_role_title
    from engines.progression.services.training import has_finished_prologue
    from engines.registry import (
        CHALLENGE_SCREENS,
        DEFAULT_COMPLETION,
        DEFAULT_REGISTRY,
        DEFAULT_TRAINING,
        create_challenge_session,
        list_training_notes,
        resume_or_create_session,
        screen_for_challenge,
    )

    if persistent.unlocked_endings is None:
        persistent.unlocked_endings = set()

    def get_active_language():
        return normalize_language(_preferences.language)

    def get_player_role_display():
        return get_role_title(player_role_id, get_active_language())

    def set_player_role(role_id):
        global player_role_id, player_role
        player_role_id = role_id
        player_role = get_role_title(role_id, "pt_br")

    def get_mentor_rank_title(char_id):
        return DEFAULT_BOND.get_bond_rank_title(
            get_mentor_rank(char_id), get_active_language()
        )

    def get_mentor_display_name(mentor_id):
        """Nome da mentora no idioma ativo (as telas exibem com `substitute False`, então traduz aqui)."""
        return __(MENTOR_DISPLAY_NAMES.get(mentor_id, mentor_id.title()))

    def show_affinity_toast_message(char_id, delta):
        if delta > 0:
            show_affinity_gains({char_id: delta})

    def show_affinity_gains(gains, prefix=""):
        """Um aviso só para todas as mentoras: um segundo aviso apagaria o primeiro. `gains`: {mentora: pontos}."""
        parts = ["{} +{}".format(get_mentor_display_name(char_id), points) for char_id, points in gains.items()]
        if parts:
            _emit_affinity_toast(prefix + " • ".join(parts) + " ♪")

    def add_shared_affinity(char_ids, delta):
        """Dá os mesmos pontos a várias mentoras, com um aviso único."""
        for char_id in char_ids:
            add_affinity(char_id, delta, show_toast=False)
        show_affinity_gains({char_id: delta for char_id in char_ids})

    def _emit_affinity_toast(message):
        if not (message and persistent.show_affinity_toast):
            return
        dj_play_sfx(DJ_SFX_AFFINITY)
        if renpy.has_screen("affinity_toast"):
            renpy.show_screen("affinity_toast", message=message)
        else:
            renpy.notify(message)

    def introduce_mentor(char_id):
        if char_id not in known_mentors:
            known_mentors.append(char_id)

    def get_mentor_rank(char_id):
        return DEFAULT_BOND.get_bond_rank(affinity_points.get(char_id, 0))

    def add_affinity(char_id, delta, show_toast=True):
        if delta == 0:
            return 0

        old_points = affinity_points.get(char_id, 0)
        new_points = DEFAULT_BOND.add_points(old_points, delta)
        affinity_points[char_id] = new_points

        unlocked = DEFAULT_BOND.newly_unlocked_bond_events(
            char_id=char_id,
            old_points=old_points,
            new_points=new_points,
            completed_events=completed_bond_events,
            available_events=available_bond_events,
        )
        for event_id in unlocked:
            if event_id not in available_bond_events:
                available_bond_events.append(event_id)

        if show_toast and delta > 0:
            show_affinity_toast_message(char_id, delta)

        return new_points

    def combine_chapter_mastery(challenge_ids):
        """Rank do capítulo = o mais fraco entre os desafios dele (sem registro conta como B)."""
        return combine_mastery_ranks(
            [challenge_mastery.get(challenge_id, {}).get(KEY_RANK) for challenge_id in challenge_ids]
        )

    def record_challenge_completion(challenge_id, mentor_ids, max_hint_tier, failed_attempts=0):
        """Registra Maestria anti-farm e distribui a afinidade entre uma ou mais mentoras."""
        outcome = DEFAULT_COMPLETION.settle(
            challenge_mastery, challenge_id, max_hint_tier, failed_attempts, mentor_ids
        )
        challenge_mastery[challenge_id] = outcome.record
        for target_id, points in outcome.grants.items():
            add_affinity(target_id, points, show_toast=False)
        show_affinity_gains(outcome.grants)
        return outcome.rank, outcome.affinity_delta

    def record_training_completion(challenge_id, payload):
        """Grava o resultado do treino em persistent (melhor Rank, pontos com teto) e devolve o Rank."""
        rank, updated = DEFAULT_TRAINING.record(
            dict(persistent.dj_training_mastery or {}),
            challenge_id,
            read_max_hint_tier(payload),
            read_failed_attempts(payload),
        )
        persistent.dj_training_mastery = updated
        renpy.save_persistent()
        return rank

    def sync_training_points():
        """Entrega ao save atual os pontos de treino pendentes (1 vez por desafio, só depois do Prólogo)."""
        global training_delivered, prologue_completed
        prologue_completed = has_finished_prologue(prologue_completed, player_role_id, show_vn_hud)
        grants, training_delivered = DEFAULT_TRAINING.pending_grants(
            dict(persistent.dj_training_mastery or {}),
            dict(training_delivered or {}),
            prologue_completed=prologue_completed,
        )
        for mentor_id, points in grants.items():
            add_affinity(mentor_id, points, show_toast=False)
        show_affinity_gains(grants, prefix=__("Treino") + ": ")

    config.after_load_callbacks.append(sync_training_points)

    def resume_bgm_after_load():
        """Saves feitos antes de a faixa existir não guardam música: sem isto, a história seguiria muda."""
        if dj_bgm_silenced:
            return
        dj_play_bgm(dj_scene_bgm if dj_active_session is None else DJ_BGM_CHALLENGE)

    config.after_load_callbacks.append(resume_bgm_after_load)

    def complete_prologue():
        """Fim do Prólogo: libera o menu Desafios e entrega a este save os pontos de treino pendentes."""
        global prologue_completed
        prologue_completed = True
        persistent.dj_training_unlocked = True
        sync_training_points()

    from engines.core.mission_briefing import should_auto_open, with_seen

    def _mission_seen_ids():
        """Cartões já lidos: no treino (sem save) valem os do persistent; na história, os do save."""
        return persistent.dj_mission_seen if dj_training_active else mission_seen

    def should_open_mission(challenge_id):
        """True na 1ª entrada do desafio (o cartão abre sozinho)."""
        return should_auto_open(challenge_id, _mission_seen_ids())

    def mark_mission_seen(challenge_id):
        """Marca o cartão como lido. Atribui uma lista nova para o Ren'Py registrar a mudança."""
        global mission_seen
        if dj_training_active:
            persistent.dj_mission_seen = with_seen(persistent.dj_mission_seen, challenge_id)
        else:
            mission_seen = with_seen(mission_seen, challenge_id)

    def get_visible_notes():
        """Notas que o Caderno mostra. O treino abre sem save: valem as notas que os desafios dele ensinam."""
        return list_training_notes() if dj_training_active else unlocked_notes

    def unlock_note(note_id):
        if note_id not in unlocked_notes:
            unlocked_notes.append(note_id)

    def play_voice_tag(char_id, tag):
        """Dispara clipe curto de voz JP se o .ogg existir, sem falhar durante protótipos."""
        path = "audio/voice/{}_{}.ogg".format(char_id, tag)
        if renpy.loadable(path):
            renpy.voice(path)

    def dj_impact(transition_obj):
        """Aplica impacto visual (ex.: vpunch/hpunch) respeitando a preferência de acessibilidade."""
        if not persistent.reduce_motion:
            renpy.with_statement(transition_obj)
