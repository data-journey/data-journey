## Estado Mutável Save-Safe, Personagens e Helpers de Progressão
## Contrato oficial: openspec/specs/progression-and-affinity/spec.md

## 0. Constantes de Estado (Zero Magic Strings / Magic Numbers)
define DEFAULT_PLAYER_NAME = "Ren"
define MAX_PLAYER_NAME_LENGTH = 16
define DEFAULT_ROLE_ID = "aspirante_zero"
define DEFAULT_CHAPTER_LABEL = "CAP. 0 • OPEN HOUSE"

## 1. Estado Mutável por Playthrough (default = Save/Load e Rollback seguros)
default player_name = DEFAULT_PLAYER_NAME
default player_role_id = DEFAULT_ROLE_ID
default player_role = "Aspirante Zero"
default current_chapter_label = DEFAULT_CHAPTER_LABEL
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

## 2. Estado Persistente entre Playthroughs e Acessibilidade
default persistent.unlocked_endings = set()
default persistent.show_affinity_toast = True
default persistent.reduce_motion = False

## 3. Definições Imutáveis de Personagens (define)
define mc = Character("[player_name]", color="#38BDF8")
define yara = Character("Yara", color="#F472B6")
define lia = Character("Lia", color="#FACC15")
define narrator = Character(None)

## 4. Metadados Imutáveis das Mentoras (para HUD e Toast)
define MENTOR_DISPLAY_NAMES = {
    "yara": "Yara",
    "lia": "Lia",
    "dba": "DBA",
    "analytics": "Analytics",
}

## 5. Transformações Expressivas (ATL)
transform hop:
    yoffset 0
    easein 0.08 yoffset -22
    easeout 0.08 yoffset 0

## 6. Funções Auxiliares Conectadas aos Motores Python Puros
init python:
    from engines.contracts import normalize_language
    from engines.glossary import DEFAULT_GLOSSARY, MangaDeckSession
    from engines.progression import DEFAULT_PROGRESSION
    from engines.registry import DEFAULT_REGISTRY

    if persistent.unlocked_endings is None:
        persistent.unlocked_endings = set()

    def get_active_language():
        return normalize_language(_preferences.language)

    def get_player_role_display():
        return DEFAULT_PROGRESSION.get_role_title(player_role_id, get_active_language())

    def set_player_role(role_id):
        global player_role_id, player_role
        player_role_id = role_id
        player_role = DEFAULT_PROGRESSION.get_role_title(role_id, "pt_br")

    def get_mentor_rank_title(char_id):
        return DEFAULT_PROGRESSION.get_bond_rank_title(
            get_mentor_rank(char_id), get_active_language()
        )

    def show_affinity_toast_message(char_id, delta):
        if not (delta > 0 and persistent.show_affinity_toast):
            return
        display = MENTOR_DISPLAY_NAMES.get(char_id, char_id.title())
        message = "{} +{} ♪".format(display, delta)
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
        return DEFAULT_PROGRESSION.get_bond_rank(affinity_points.get(char_id, 0))

    def add_affinity(char_id, delta, show_toast=True):
        if delta == 0:
            return 0

        old_points = affinity_points.get(char_id, 0)
        new_points = max(0, old_points + delta)
        affinity_points[char_id] = new_points

        unlocked = DEFAULT_PROGRESSION.newly_unlocked_bond_events(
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

    def record_challenge_completion(challenge_id, mentor_id, max_hint_tier):
        rank, affinity_delta, updated = DEFAULT_PROGRESSION.apply_challenge_mastery(
            challenge_mastery=challenge_mastery,
            challenge_id=challenge_id,
            max_hint_tier=max_hint_tier,
        )
        challenge_mastery[challenge_id] = updated
        if affinity_delta > 0 and mentor_id:
            add_affinity(mentor_id, affinity_delta, show_toast=True)
        return rank, affinity_delta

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
