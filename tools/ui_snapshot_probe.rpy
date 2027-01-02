## Sonda de `tools/ui_snapshots.py`: entra só na cópia temporária do jogo, nunca em game/.
## Abre cada tela num estado conhecido, fotografa e sai. Idioma e pasta vêm de variáveis de ambiente.

define config.label_overrides = {"start": "dj_snapshots"}

label main_menu:
    return

init 999 python:
    import os
    from engines.challenges.backpack_filter.rules import COND_ELSE, COND_R_OR_SR, COND_SR, COND_SSR, RULE_ACTION, RULE_CONDITION
    from engines.challenges.backpack_filter.session import BackpackFilterSession
    from engines.challenges.fix_functions.rules import CORRECT_CHOICES
    from engines.challenges.fix_functions.session import FixFunctionsSession
    from engines.challenges.first_assert.content import CHALLENGE_ID_FIRST_ASSERT
    from engines.challenges.first_function.content import CHALLENGE_ID_FIRST_FUNCTION
    from engines.challenges.function_result.content import CHALLENGE_ID_FUNCTION_RESULT
    from engines.challenges.weekly_report.content import CHALLENGE_ID_WEEKLY_REPORT
    from engines.challenges.greeting_label.content import CHALLENGE_ID_GREETING_LABEL
    from engines.challenges.clean_name.content import CHALLENGE_ID_CLEAN_NAME
    from engines.challenges.active_player.content import CHALLENGE_ID_ACTIVE_PLAYER
    from engines.challenges.champion.content import CHALLENGE_ID_CHAMPION
    from engines.challenges.podium.content import CHALLENGE_ID_PODIUM
    from engines.challenges.hourly_total.content import CHALLENGE_ID_HOURLY_TOTAL
    from engines.challenges.party_list.content import CHALLENGE_ID_PARTY_LIST
    from engines.challenges.player_card.content import CHALLENGE_ID_PLAYER_CARD
    from engines.challenges.player_stack.content import CHALLENGE_ID_PLAYER_STACK
    from engines.challenges.player_status.content import CHALLENGE_ID_PLAYER_STATUS
    from engines.challenges.goal_check.content import CHALLENGE_ID_GOAL_CHECK
    from engines.challenges.read_error.content import CHALLENGE_ID_READ_ERROR
    from engines.challenges.total_gems.content import CHALLENGE_ID_TOTAL_GEMS
    from engines.challenges.welcome_message.content import CHALLENGE_ID_WELCOME_MESSAGE
    from engines.data.glossary_model import NOTE_AND_OR_NOT, NOTE_APPEND, NOTE_COMPARISON, NOTE_COMPREHENSION, NOTE_COUNT_GROUP, NOTE_MATCH_BY_ID, NOTE_IMPORT, NOTE_DATES, NOTE_CSV, NOTE_JSON, NOTE_CLASS, NOTE_METHOD, NOTE_INHERITANCE, NOTE_SUPER, NOTE_RAISE, NOTE_DICT, NOTE_F_STRING, NOTE_FUNCTION, NOTE_GET, NOTE_LAMBDA, NOTE_LIST_INDEX, NOTE_LIST_OF_DICTS, NOTE_SLICE, NOTE_READ_ERROR, NOTE_SCOPE, NOTE_SET, NOTE_SORTED, NOTE_TEXT_METHODS, NOTE_TRY_EXCEPT, NOTE_TYPES_INT, NOTE_VARIABLE_TEXT
    from engines.challenges.missing_level.content import CHALLENGE_ID_MISSING_LEVEL
    from engines.challenges.skip_blank.content import CHALLENGE_ID_SKIP_BLANK
    from engines.challenges.collect_ids.content import CHALLENGE_ID_COLLECT_IDS
    from engines.challenges.unique_ids.content import CHALLENGE_ID_UNIQUE_IDS
    from engines.challenges.count_countries.content import CHALLENGE_ID_COUNT_COUNTRIES
    from engines.challenges.match_ids.content import CHALLENGE_ID_MATCH_IDS
    from engines.challenges.import_hour.content import CHALLENGE_ID_IMPORT_HOUR
    from engines.challenges.read_hour.content import CHALLENGE_ID_READ_HOUR
    from engines.challenges.read_csv.content import CHALLENGE_ID_READ_CSV
    from engines.challenges.player_mould.content import CHALLENGE_ID_PLAYER_MOULD
    from engines.challenges.player_answers.content import CHALLENGE_ID_PLAYER_ANSWERS
    from engines.challenges.suspect_account.content import CHALLENGE_ID_SUSPECT_ACCOUNT
    from engines.challenges.call_mother.content import CHALLENGE_ID_CALL_MOTHER
    from engines.challenges.stop_report.content import CHALLENGE_ID_STOP_REPORT
    from engines.challenges.same_second.content import CHALLENGE_ID_SAME_SECOND
    from engines.challenges.who_came_back.content import CHALLENGE_ID_WHO_CAME_BACK
    from engines.challenges.sort_cards.content import CHALLENGE_ID_SORT_CARDS
    from engines.challenges.sort_points.content import CHALLENGE_ID_SORT_POINTS
    from engines.challenges.loop_sum.session import LoopSumSession
    from engines.data.glossary import DEFAULT_GLOSSARY
    from engines.challenges.training_extras.event_filter import CHALLENGE_ID_EXTRA_EVENT_FILTER
    from engines.challenges.training_extras.sr_stock import CHALLENGE_ID_EXTRA_SR_STOCK
    from engines.data.datasets import ACTION_KEEP, ACTION_LOCK_SSR, ACTION_SELL

    DJ_SNAPSHOT_DIR = os.environ["DJ_SNAPSHOT_DIR"]
    DJ_SNAPSHOT_LANGUAGE = os.environ["DJ_SNAPSHOT_LANGUAGE"] or None
    ## Tempo para a tela terminar de entrar (dj_toast_fade leva 0,22 s)
    DJ_SNAPSHOT_SETTLE_SECONDS = 0.3

    ## Condição da regra 2 em cada filtro: a única parte que muda entre a história e o treino
    DJ_KEEP_CONDITIONS = {CH00_CHALLENGE_ID: COND_R_OR_SR, CHALLENGE_ID_EXTRA_EVENT_FILTER: COND_SR}

    class DJSnapshotChoice(object):
        """Uma opção do menu de escolhas, só com o que a tela lê."""

        def __init__(self, caption):
            self.caption = caption
            self.action = NullAction()
            self.kwargs = {}

    class DJSnapshotLine(object):
        """Uma fala do histórico, só com o que a tela lê."""
        kind = "adv"

        def __init__(self, who, what):
            self.who = who
            self.what = what

    def dj_solve(session):
        """Deixa o rascunho da Session na resposta certa."""
        if isinstance(session, BackpackFilterSession):
            keep_condition = DJ_KEEP_CONDITIONS[session.engine.definition.challenge_id]
            correct_rules = ((COND_SSR, ACTION_LOCK_SSR), (keep_condition, ACTION_KEEP), (COND_ELSE, ACTION_SELL))
            for rule, (condition, action) in zip(session.rules, correct_rules):
                rule[RULE_CONDITION] = condition
                rule[RULE_ACTION] = action
        elif isinstance(session, LoopSumSession):
            session.draft = dict(session.engine.variant.correct_draft)
        else:
            session.choices = dict(CORRECT_CHOICES)

    def dj_shot(name):
        """Espera a tela assentar e grava `<nome>.png`."""
        ui.timer(DJ_SNAPSHOT_SETTLE_SECONDS, action=Return(True))
        ui.interact()
        renpy.screenshot(os.path.join(DJ_SNAPSHOT_DIR, name + ".png"))

    def dj_shoot_screen(name, screen_name, **arguments):
        renpy.show_screen(screen_name, **arguments)
        dj_shot(name)
        renpy.hide_screen(screen_name)

    def dj_shoot_challenge(prefix, challenge_id):
        """Pendente, erro (rascunho inicial testado), dica 3 e sucesso, com o seletor de versões aberto no erro."""
        screen_name = screen_for_challenge(challenge_id)
        language = get_active_language()
        renpy.show_screen(screen_name, challenge_id=challenge_id)
        dj_shot(prefix + "_1_pendente")
        session = renpy.get_screen(screen_name).scope["session"]
        session.run_tests(language)
        dj_shot(prefix + "_2_erro")
        session.toggle_line_picker(next(line.line_id for line in session.code_lines() if line.is_editable))
        dj_shot(prefix + "_2_erro_seletor")
        session.choose_line_option(session.open_line_id, next(option.token for option in session.line_options(session.open_line_id) if not option.is_current))
        dj_shot(prefix + "_2_reteste")
        session.reset_draft()
        session.run_tests(language)
        for _tier in range(SCAFFOLD_HINT_TIER + 1):
            session.request_hint(language)
        dj_shot(prefix + "_3_dica")
        session.run_tests(language)
        session.open_walkthrough()
        dj_shot(prefix + "_3_passo_a_passo")
        dj_solve(session)
        session.run_tests(language)
        if not session.can_complete:
            raise Exception("A resposta certa não passou em " + challenge_id)
        dj_shot(prefix + "_4_sucesso")
        renpy.hide_screen(screen_name)

    def dj_shoot_training(prefix, challenge_id):
        """Treino usa as mesmas telas da história: basta o erro com o último seletor aberto e o sucesso."""
        screen_name = screen_for_challenge(challenge_id)
        renpy.show_screen(screen_name, challenge_id=challenge_id)
        ui.timer(0.01, action=Return(True))
        ui.interact()
        renpy.hide_screen("dj_mission_card")
        session = renpy.get_screen(screen_name).scope["session"]
        session.run_tests(get_active_language())
        tallest_line = max(session.code_lines(), key=lambda line: (len(session.line_options(line.line_id)), line.line_no))
        session.toggle_line_picker(tallest_line.line_id)
        dj_shot(prefix + "_1_erro_seletor")
        dj_solve(session)
        session.run_tests(get_active_language())
        dj_shot(prefix + "_2_sucesso")
        renpy.hide_screen(screen_name)

    def dj_shoot_typed(prefix, challenge_id, attempts):
        """Desafio digitado: cartão, pendente, 1 foto por tentativa (a última é a certa) e blocos."""
        screen_name = screen_for_challenge(challenge_id)
        language = get_active_language()
        renpy.show_screen(screen_name, challenge_id=challenge_id)
        dj_shot(prefix + "_0_cartao")
        renpy.hide_screen("dj_mission_card")
        dj_shot(prefix + "_1_pendente")
        session = renpy.get_screen(screen_name).scope["session"]
        line_ids = [line.line_id for line in session.code_lines() if line.is_editable]
        for shot_name, pieces in attempts:
            for line_id, piece in zip(line_ids, pieces):
                session.set_piece(line_id, piece)
            session.run_tests(language)
            dj_shot(prefix + shot_name)
        if not session.can_complete:
            raise Exception("A resposta certa não passou em " + challenge_id)
        session.switch_mode()
        session.toggle_line_picker(line_ids[-1])
        dj_shot(prefix + "_5_blocos")
        renpy.hide_screen(screen_name)

    def dj_shoot_mission(prefix, challenge_id):
        session = {
            CH00_CHALLENGE_ID: BackpackFilterSession,
            CH00_LOOP_CHALLENGE_ID: LoopSumSession,
            CH00_FIX_CHALLENGE_ID: FixFunctionsSession,
        }[challenge_id](DEFAULT_REGISTRY.get(challenge_id))
        dj_shoot_screen(prefix, "dj_mission_card", session=session, active_lang=get_active_language())

    def dj_shoot_guide(prefix, note_id):
        renpy.show_screen("manga_panel", note_id=note_id, is_overlay=True)
        dj_shot(prefix + "_1")
        deck = renpy.get_screen("manga_panel").scope["deck"]
        while not deck.is_last:
            deck.next_page()
            dj_shot("{}_{}".format(prefix, deck.page_number))
        renpy.hide_screen("manga_panel")

label dj_snapshots:
    $ renpy.change_language(DJ_SNAPSHOT_LANGUAGE, force=True)
    $ persistent.reduce_motion = True
    $ quick_menu = False
    $ mission_seen = list(CH00_TRIO_CHALLENGE_IDS)
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    scene bg pixelneko_data_room

    $ dj_shoot_screen("00_cracha", "name_badge")
    $ dj_shoot_screen("01_menu_principal", "main_menu")
    ## Telas do sistema: histórico com falas de verdade, para medir o texto
    python:
        _history_list = [DJSnapshotLine(__("Lia"), "EI! Para de assustar os calouros antes do café, Yara!"), DJSnapshotLine(None, "O relógio da sala marca o fim do Open House.")]
        for dj_number, dj_name in enumerate(("save", "load", "preferences", "history", "about"), 2):
            dj_shoot_screen("0{}_{}".format(dj_number, dj_name), dj_name)
        dj_shoot_screen("07_confirmar", "confirm", message=_("Sair sem entregar? O que você fez neste desafio será perdido."), yes_action=NullAction(), no_action=NullAction())
        quick_menu = True
        show_vn_hud = True
        renpy.show_screen("affinity_toast", message="{} +1 • {} +1 ♪".format(get_mentor_display_name(CH00_MENTOR_YARA), get_mentor_display_name(CH00_MENTOR_LIA)))
        dj_shoot_screen("08_dialogo", "say", who="{color=" + DJ_GOLD + "}" + __("Lia") + "{/color}", what="EI! Para de assustar os calouros antes do café, Yara!")
        renpy.hide_screen("affinity_toast")
        dj_shoot_screen("09_escolhas", "choice", items=[DJSnapshotChoice(text) for text in ("Proteger os itens SSR no topo — ninguém perdoa perder lendário!", "Colocar cinco telas perguntando 'Tem certeza mesmo?' antes de vender!")])
        quick_menu = False
        show_vn_hud = False
        dj_training_active = True
        dj_shoot_screen("40_caderno_no_treino", "notebook_glossary", in_challenge=True)
        dj_training_active = False
    python:
        dj_training_active = True
        for dj_number, dj_challenge_id in enumerate((CHALLENGE_ID_EXTRA_EVENT_FILTER, CHALLENGE_ID_EXTRA_SR_STOCK), 1):
            dj_shoot_training("7{}_treino".format(dj_number), dj_challenge_id)
        dj_training_active = False
    python:
        for dj_number, dj_challenge_id in enumerate(CH00_TRIO_CHALLENGE_IDS, 1):
            dj_shoot_mission("1{}_cartao_missao".format(dj_number), dj_challenge_id)
            dj_shoot_challenge("2{}_desafio".format(dj_number), dj_challenge_id)
        for dj_number, dj_note_id in enumerate((CH00_NOTE_ALGO, CH00_NOTE_LOOP, CH00_NOTE_TESTING), 1):
            unlock_note(dj_note_id)
            dj_shoot_guide("3{}_guia_manga".format(dj_number), dj_note_id)
        dj_shoot_screen("34_caderno_nota_longa", "notebook_glossary", initial_note_id=CH00_NOTE_TESTING)

    $ dj_shoot_screen("81_roda_inicio", "dj_question_wheel", wheel_name="ch01_ep1_lia_wheel", exit_caption="Vamos digitar")
    $ dj_questions_asked = {"ch01_ep1_lia_wheel": ["python"]}
    $ dj_shoot_screen("82_roda_com_marca", "dj_question_wheel", wheel_name="ch01_ep1_lia_wheel", exit_caption="Vamos digitar", hidden_ids=("ctrl_v",))
    python:
        dj_chat_channel = "general"
        for dj_member, dj_text in (("bento", "Temos gente nova! 🎉 Bem-vindo, VISITOR! 🚀"), ("me", "Obrigado! Ass.: ex-VISITOR"), ("gamer", "eu só fui dormir"), ("gamer", "EU TAVA NO DENTISTA")):
            dj_post_message(dj_member, dj_text)
        renpy.show_screen("dj_chat")
        dj_shoot_screen("85_chat_mensagem", "dj_chat_line", who="Bento", what="Temos gente nova!")
        dj_shoot_screen("86_chat_resposta", "dj_chat_reply", items=[DJSnapshotChoice(text) for text in ("Bom dia! O erro foi nosso.", "O sistema exagerou. A gente conversou com ele.", "Eu também recebi. Doeu aqui também.")])
        dj_close_chat()
    python:
        dj_episode_id = "ch01_ep4"
        available_bond_events = ["lia_bond_1"]
        dj_shoot_screen("87_tempo_livre", "dj_free_time", title="O fim do expediente", places_name="ch01_ep4_places")
        available_bond_events = []
        dj_episode_id = EPISODE_CH00
    python:
        dj_episode_id = "ch01_ep4"
        available_bond_events = ["lia_bond_1"]
        dj_shoot_screen("90_onde_parei", "dj_recap")
        available_bond_events = []
        dj_episode_id = EPISODE_CH00
    python:
        for dj_map_scene, dj_map_start in (("street", (1058, 700)), ("home", (1200, 540)), ("cafe", (840, 660)), ("studio", (960, 700))):
            dj_shoot_screen("88_mapa_" + dj_map_scene, "dj_walk_world", day_episode_id="ch01_ep3", scene_id=dj_map_scene, start=dj_map_start, facing=3, visited=("cafe",) if dj_map_scene == "street" else (), people=DJ_WALK_PEOPLE.get(dj_map_scene, ()))
    scene bg player_bedroom
    $ dj_shoot_screen("89_casa", "dj_home")
    scene bg pixelneko_data_room
    $ dj_shoot_screen("83_abertura_episodio", "dj_episode_opening", episode_id="ch01_ep8")
    python:
        dj_quoted_name = '"{}"'.format(player_name)
        dj_shoot_typed("80_digitado", CHALLENGE_ID_GREETING_LABEL, (
            ("_2_erro_python", (dj_quoted_name[:-1], "player_name")),
            ("_2_erro_espaco", ('"{} "'.format(player_name), "player_name")),
            ("_4_sucesso", (dj_quoted_name, "player_name")),
        ))
        dj_shoot_typed("91_f_string", CHALLENGE_ID_WELCOME_MESSAGE, (
            ("_2_igual_para_todos", ('"Welcome, player!"',)),
            ("_2_sem_f", ('"Welcome, {player_name}!"',)),
            ("_2_colado", ('"Welcome, " + player_name + "!"',)),
            ("_4_sucesso", ('f"Welcome, {player_name}!"',)),
        ))
        dj_shoot_typed("94_nome_limpo", CHALLENGE_ID_CLEAN_NAME, (
            ("_2_nada_mudou", ("player_name", "player_name")),
            ("_2_sem_parenteses", ("player_name.strip", "player_name.lower()")),
            ("_4_sucesso", ("player_name.strip()", "player_name.lower()")),
        ))
        dj_shoot_typed("95_ler_erro", CHALLENGE_ID_READ_ERROR, (
            ("_2_primeiro_grito", ("player_name.strip()", "player_name.lower()", 'f"Welcome, {player_nome}!"', "Message")),
            ("_2_segundo_grito", ("player_name.strip()", "player_name.lower()", 'f"Welcome, {player_name}!"', "Message")),
            ("_4_sucesso", ("player_name.strip()", "player_name.lower()", 'f"Welcome, {player_name}!"', "message")),
        ))
        dj_shoot_typed("98_trenzinho", CHALLENGE_ID_TOTAL_GEMS, (
            ("_2_grudou", ("store_a + store_b",)),
            ("_2_metade", ("int(store_a) + store_b",)),
            ("_4_sucesso", ("int(store_a) + int(store_b)",)),
        ))
        dj_shoot_typed("99_sim_ou_nao", CHALLENGE_ID_GOAL_CHECK, (
            ("_2_depende", ('"depends"',)),
            ("_2_meta_exata", ("total > goal",)),
            ("_4_sucesso", ("total >= goal",)),
        ))
        dj_shoot_typed("102_descansando", CHALLENGE_ID_PLAYER_STATUS, (
            ("_2_em_branco", ("", "")),
            ("_2_dois_pontos", ("elif days_away <= 7", 'status = "RESTING"')),
            ("_2_outro_if", ("if days_away <= 7:", 'status = "RESTING"')),
            ("_4_sucesso", ("elif days_away <= 7:", 'status = "RESTING"')),
        ))
        dj_shoot_typed("103_academia", CHALLENGE_ID_ACTIVE_PLAYER, (
            ("_2_so_login", ("", "active = recent_login")),
            ("_2_or", ("has_played = matches > 0", "active = recent_login or has_played")),
            ("_4_sucesso", ("has_played = matches > 0", "active = recent_login and has_played")),
        ))
        dj_shoot_typed("105_coroa", CHALLENGE_ID_CHAMPION, (
            ("_2_segundo", ("champion = top_players[1]",)),
            ("_2_porta_errada", ("champion = top_players[2]",)),
            ("_4_sucesso", ("champion = top_players[0]",)),
        ))
        dj_shoot_typed("106_podio", CHALLENGE_ID_PODIUM, (
            ("_2_dois", ("podium = top_players[0:2]",)),
            ("_2_quatro", ("podium = top_players[0:4]",)),
            ("_4_sucesso", ("podium = top_players[0:3]",)),
        ))
        dj_shoot_typed("109_total", CHALLENGE_ID_HOURLY_TOTAL, (
            ("_2_ultima_hora", ("", "total = 0")),
            ("_2_sem_total", ("", "")),
            ("_4_sucesso", ("total = 0", "")),
        ))
        dj_shoot_typed("110_festa", CHALLENGE_ID_PARTY_LIST, (
            ("_2_em_branco", ("", "")),
            ("_2_append_com_igual", ("played = []", "played = played.append(matches)")),
            ("_4_sucesso", ("played = []", "played.append(matches)")),
        ))
        dj_shoot_typed("112_ficha", CHALLENGE_ID_PLAYER_CARD, (
            ("_2_posicao", ("matches = player[2]",)),
            ("_2_sem_aspas", ("matches = player[matches]",)),
            ("_4_sucesso", ('matches = player["matches"]',)),
        ))
        dj_shoot_typed("113_pilha", CHALLENGE_ID_PLAYER_STACK, (
            ("_2_sem_recuo", ('total = total + player["matches"]',)),
            ("_4_sucesso", ('    total = total + player["matches"]',)),
        ))
        dj_shoot_typed("116_funcao", CHALLENGE_ID_FIRST_FUNCTION, (
            ("_2_em_branco", ("", "")),
            ("_4_sucesso", ("def count_active_players(players):", "    return total")),
        ))
        dj_shoot_typed("118_escopo", CHALLENGE_ID_FUNCTION_RESULT, (
            ("_2_total", ("active = total",)),
            ("_4_sucesso", ("active = count_active_players(server)",)),
        ))
        dj_shoot_typed("120_assert", CHALLENGE_ID_FIRST_ASSERT, (
            ("_2_print", ("print(result)",)),
            ("_4_sucesso", ("assert result == 3",)),
        ))
        dj_shoot_typed("121_relatorio", CHALLENGE_ID_WEEKLY_REPORT, (
            ("_2_sem_if", ('    name = player["name"]', "", "", 'report = "Active: {len(active)}"')),
            ("_4_sucesso", ('    name = player["name"].strip().lower()', '    if int(player["matches"]) > 0:', "        active.append(name)", 'report = f"Active: {len(active)}"')),
        ))
        dj_shoot_typed("122_pular", CHALLENGE_ID_SKIP_BLANK, (
            ("_2_outro_erro", ("except KeyError:", "pass")),
            ("_2_pega_tudo", ("except:", "skipped = skipped + 1")),
            ("_4_sucesso", ("except ValueError:", "skipped = skipped + 1")),
        ))
        dj_shoot_typed("124_sem_nivel", CHALLENGE_ID_MISSING_LEVEL, (
            ("_2_colchete", ('player["level"]',)),
            ("_2_sem_reserva", ('player.get("level")',)),
            ("_4_sucesso", ('player.get("level", "no level")',)),
        ))
        dj_shoot_typed("126_ordenar", CHALLENGE_ID_SORT_POINTS, (
            ("_2_menor_primeiro", ("sorted(points)",)),
            ("_4_sucesso", ("sorted(points, reverse=True)",)),
        ))
        dj_shoot_typed("128_lambda", CHALLENGE_ID_SORT_CARDS, (
            ("_2_texto", ('"points"',)),
            ("_2_outro_campo", ('lambda player: player["id"]',)),
            ("_4_sucesso", ('lambda player: player["points"]',)),
        ))
        dj_shoot_typed("130_comprehension", CHALLENGE_ID_COLLECT_IDS, (
            ("_2_ficha_inteira", ("players",)),
            ("_2_sem_for", ('player["id"]',)),
            ("_4_sucesso", ('[player["id"] for player in players]',)),
        ))
        dj_shoot_typed("132_set", CHALLENGE_ID_UNIQUE_IDS, (
            ("_2_repetido", ("sorted(ids)",)),
            ("_4_sucesso", ("set(ids)",)),
        ))
        dj_shoot_typed("134_contar", CHALLENGE_ID_COUNT_COUNTRIES, (
            ("_2_sempre_um", ("1", "1")),
            ("_2_um_a_mais", ("1", "counts[country] + 1")),
            ("_4_sucesso", ("0", "counts[country] + 1")),
        ))
        dj_shoot_typed("136_cruzar", CHALLENGE_ID_MATCH_IDS, (
            ("_2_todos", ("player_id in country_ids",)),
            ("_4_sucesso", ("player_id in event_ids",)),
        ))
        dj_shoot_typed("138_import", CHALLENGE_ID_IMPORT_HOUR, (
            ("_2_vazio", ("",)),
            ("_2_copia", ("def local_hour(hour): return (hour + 15) % 24",)),
            ("_4_sucesso", ("from local_time import local_hour",)),
        ))
        dj_shoot_typed("140_data", CHALLENGE_ID_READ_HOUR, (
            ("_2_data_inteira", ("text",)),
            ("_2_pergunta_ao_texto", ("text.hour",)),
            ("_4_sucesso", ("moment.hour",)),
        ))
        dj_shoot_typed("142_csv", CHALLENGE_ID_READ_CSV, (
            ("_2_rei_cortado", ('[line.split(",") for line in file]',)),
            ("_2_sem_csv", ("reader(file)",)),
            ("_4_sucesso", ("csv.reader(file)",)),
        ))
        dj_shoot_typed("144_json", CHALLENGE_ID_WHO_CAME_BACK, (
            ("_2_ainda_texto", ("text", "player")),
            ("_2_todo_mundo", ("json.loads(text)", "player")),
            ("_4_sucesso", ("json.loads(text)", 'player["days"] > 1')),
        ))
        for dj_prefix, dj_id, dj_attempts in (
            ("146_classe", CHALLENGE_ID_PLAYER_MOULD, (("_2_sem_self", ("level = level", "country = country")), ("_4_sucesso", ("self.level = level", "self.country = country")))),
            ("148_metodo", CHALLENGE_ID_PLAYER_ANSWERS, (("_2_sem_self", ("days > 1",)), ("_4_sucesso", ("self.days > 1",)))),
            ("150_heranca", CHALLENGE_ID_SUSPECT_ACCOUNT, (("_2_sem_mae", ("",)), ("_4_sucesso", ("(Player)",)))),
            ("152_super", CHALLENGE_ID_CALL_MOTHER, (("_2_copiou", ("self.name = name; self.days = days",)), ("_4_sucesso", ("super().__init__(name, days)",)))),
            ("154_raise", CHALLENGE_ID_STOP_REPORT, (("_2_sem_recado", ("raise ValueError",)), ("_4_sucesso", ('raise ValueError("totals differ")',)))),
            ("156_segundo", CHALLENGE_ID_SAME_SECOND, (("_2_todo_mundo", ("json.loads(text)", "row", "counts.get(row[0], 0) + 1")), ("_4_sucesso", ("json.loads(text)", "row[1] == 0", "counts.get(row[0], 0) + 1")))),
        ):
            dj_shoot_typed(dj_prefix, dj_id, dj_attempts)
        for dj_number, dj_note_id in ((92, NOTE_VARIABLE_TEXT), (93, NOTE_F_STRING), (96, NOTE_TEXT_METHODS), (97, NOTE_READ_ERROR), (100, NOTE_TYPES_INT), (101, NOTE_COMPARISON), (104, NOTE_AND_OR_NOT), (107, NOTE_LIST_INDEX), (108, NOTE_SLICE), (111, NOTE_APPEND), (114, NOTE_DICT), (115, NOTE_LIST_OF_DICTS), (117, NOTE_FUNCTION), (119, NOTE_SCOPE), (123, NOTE_TRY_EXCEPT), (125, NOTE_GET), (127, NOTE_SORTED), (129, NOTE_LAMBDA), (131, NOTE_COMPREHENSION), (133, NOTE_SET), (135, NOTE_COUNT_GROUP), (137, NOTE_MATCH_BY_ID), (139, NOTE_IMPORT), (141, NOTE_DATES), (143, NOTE_CSV), (145, NOTE_JSON), (147, NOTE_CLASS), (149, NOTE_METHOD), (151, NOTE_INHERITANCE), (153, NOTE_SUPER), (155, NOTE_RAISE)):
            dj_shoot_guide("{}_guia_manga".format(dj_number), dj_note_id)

    ## Um desafio em cada Rank: mostra as 3 cores e o botão de replay
    $ challenge_mastery = {dj_id: {"rank": dj_rank, "affinity_awarded": 0} for dj_id, dj_rank in zip(CH00_TRIO_CHALLENGE_IDS, (RANK_S, RANK_A, RANK_B))}
    $ affinity_points[CH00_MENTOR_YARA] = 3
    $ persistent.dj_training_unlocked = True
    python:
        for dj_number, dj_tab in enumerate((DJ_TAB_CONCEPTS, DJ_TAB_BONDS, DJ_TAB_CHALLENGES, DJ_TAB_RECAP), 1):
            dj_shoot_screen("4{}_caderno_{}".format(dj_number, dj_tab), "notebook_glossary", initial_tab=dj_tab)
        dj_shoot_screen("50_menu_desafios", "dj_training_menu")
        dj_shoot_screen("60_card_final", "chapter_end_card", chapter_title=CH00_TITLE, challenge_ids=CH00_TRIO_CHALLENGE_IDS)
        dj_shoot_screen("62_card_final_com_cap1", "chapter_end_card", chapter_title=CH00_TITLE, challenge_ids=CH00_TRIO_CHALLENGE_IDS, next_label="ch01_ep1")
        dj_identify_run()
        for dj_episode_id in ("ch00", "ch01_ep2", "ch01_ep4", "ch01_ep8"):
            dj_save_episode()
        for dj_page in (EPISODE_PAGE, "auto", "1"):
            FilePage(dj_page)()
            dj_shoot_screen("84_carregar_" + dj_page, "load")
        challenge_mastery = {dj_id: {"rank": RANK_S, "affinity_awarded": 2} for dj_id in CH00_TRIO_CHALLENGE_IDS}
        dj_shoot_screen("61_card_final_tudo_s", "chapter_end_card", chapter_title=CH00_TITLE, challenge_ids=CH00_TRIO_CHALLENGE_IDS)
    ## Revisão do Cap. 2: Caderno cheio, estados do Vínculo, escolha sobre o CG e chat do Zeca
    python:
        unlocked_notes = list(DEFAULT_GLOSSARY._entries)
        dj_shoot_screen("160_caderno_cheio", "notebook_glossary", initial_note_id=NOTE_RAISE)
        dj_episode_id = "ch02_ep8"
        affinity_points[CH00_MENTOR_LIA] = 12
        available_bond_events = ["lia_bond_2"]
        completed_bond_events = ["lia_bond_1"]
        dj_shoot_screen("161_vinculos", "notebook_glossary", initial_tab=DJ_TAB_BONDS)
        dj_bond_tonight = "lia_bond_2"
        dj_shoot_screen("166_convite_aceito", "notebook_glossary", initial_tab=DJ_TAB_BONDS)
        dj_bond_tonight = ""
        quick_menu = True
        dj_shoot_screen("163_roda_quick_menu", "dj_question_wheel", wheel_name="ch02_ep8_lia_wheel", exit_caption="Voltar pro código")
        dj_chat_channel = "zeca"
        dj_post_message("zeca", "bom dia")
        renpy.show_screen("dj_chat")
        dj_shoot_screen("165_chat_zeca", "dj_chat_line", who="ZecaPudim", what="bom dia")
        dj_action = DJSnapshotChoice("Apagar a mensagem.")
        dj_action.kwargs = {"is_action": True}
        dj_shoot_screen("164_chat_acao", "dj_chat_reply", items=[dj_action, DJSnapshotChoice("Bom dia, Zeca.")])
        dj_close_chat()
    scene cg ch02_cg1
    python:
        dj_cg_actions = [DJSnapshotChoice(text) for text in ("Acenar a cada dez minutos, bem devagar.", "Deixar no escuro e digitar com a luz da tela.", "Acenar com o pé, sem parar de digitar.")]
        dj_shoot_screen("162_escolha_no_cg", "choice", items=dj_cg_actions)
    $ renpy.quit()
