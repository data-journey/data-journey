## Estado Mutável Save-Safe, Personagens e Helpers de Progressão
## Contrato oficial: openspec/specs/progression-and-affinity/spec.md

## 0. Constantes de Estado (Zero Magic Strings / Magic Numbers)
define DEFAULT_PLAYER_NAME = "Ren"
define MAX_PLAYER_NAME_LENGTH = 16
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
## Escolhas 2, 3 e 4: guardadas no save para os próximos capítulos poderem lembrar delas
default ch00_first_impression = None
default ch00_first_rule = None
default ch00_farewell = None

## Último Guia Mangá ou desafio concluído na história: diz onde um save de versão antiga continua
default dj_last_step = ""

## Cena em silêncio de propósito (dj_silence_bgm); o próximo dj_play_bgm desfaz
default dj_bgm_silenced = False

## 2. Estado Persistente entre Playthroughs e Acessibilidade
default persistent.unlocked_endings = set()
## Menu rápido visível (variável padrão das telas do Ren'Py, movida para cá pela regra de estado)
default quick_menu = True
default persistent.show_affinity_toast = True
default persistent.reduce_motion = False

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
define narrator = Character(None)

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
    easein 0.08 yoffset -22
    easeout 0.08 yoffset 0

transform dj_mini_portrait:
    zoom 0.17

## Rosto e ombros, para molduras pequenas (Cartão de Missão)
transform dj_bust_portrait:
    crop (145, 0, 360, 460)
    zoom 0.24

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
    from engines.progression.services.bond import DEFAULT_BOND
    from engines.progression.services.mastery import DEFAULT_MASTERY, RANK_A, RANK_B, RANK_S, combine_mastery_ranks
    from engines.progression.services.rewards import DEFAULT_REWARDS
    from engines.progression.roles import get_role_title
    from engines.progression.services.training import has_finished_prologue
    from engines.registry import (
        CHALLENGE_SCREENS,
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

    def sanitize_player_name(raw_name, fallback=DEFAULT_PLAYER_NAME):
        """Remove espaços extras e limita o nome do crachá ao tamanho máximo permitido."""
        cleaned = (raw_name or "").strip()
        if not cleaned:
            return fallback
        return cleaned[:MAX_PLAYER_NAME_LENGTH]

    def introduce_mentor(char_id):
        if char_id not in known_mentors:
            known_mentors.append(char_id)

    def get_mentor_rank(char_id):
        return DEFAULT_BOND.get_bond_rank(affinity_points.get(char_id, 0))

    def add_affinity(char_id, delta, show_toast=True):
        if delta == 0:
            return 0

        old_points = affinity_points.get(char_id, 0)
        new_points = max(0, old_points + delta)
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
            [challenge_mastery.get(challenge_id, {}).get("rank") for challenge_id in challenge_ids]
        )

    def record_challenge_completion(challenge_id, mentor_ids, max_hint_tier, failed_attempts=0):
        """Registra Maestria anti-farm e distribui a afinidade entre uma ou mais mentoras."""
        previous_awarded = int(
            challenge_mastery.get(challenge_id, {}).get("affinity_awarded", 0)
        )
        s_rank_limit = None
        if DEFAULT_REGISTRY.has(challenge_id):
            s_rank_limit = DEFAULT_REGISTRY.get(challenge_id).definition.max_failed_tests_for_s
        rank, affinity_delta, updated = DEFAULT_MASTERY.apply_challenge_mastery(
            challenge_mastery=challenge_mastery,
            challenge_id=challenge_id,
            max_hint_tier=max_hint_tier,
            failed_attempts=failed_attempts,
            max_failed_tests_for_s=s_rank_limit,
        )
        challenge_mastery[challenge_id] = updated

        if isinstance(mentor_ids, str):
            targets = (mentor_ids,) if mentor_ids else ()
        elif mentor_ids:
            targets = tuple(mentor_ids)
        elif DEFAULT_REGISTRY.has(challenge_id):
            targets = DEFAULT_REGISTRY.get(challenge_id).definition.effective_reward_mentors
        else:
            targets = ()

        grants = DEFAULT_REWARDS.distribute_challenge_affinity(
            targets, affinity_delta, previous_awarded=previous_awarded
        )
        for target_id, points in grants.items():
            add_affinity(target_id, points, show_toast=False)
        show_affinity_gains(grants)

        return rank, affinity_delta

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
        dj_play_bgm(DJ_BGM_OFFICE if dj_active_session is None else DJ_BGM_CHALLENGE)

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
