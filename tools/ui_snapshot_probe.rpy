## Sonda de `tools/ui_snapshots.py`: entra só na cópia temporária do jogo, nunca em game/.
## Abre cada tela num estado conhecido, fotografa e sai. Idioma e pasta vêm de variáveis de ambiente.

define config.label_overrides = {"start": "dj_snapshots"}

label main_menu:
    return

init 999 python:
    import os
    from engines.challenges.backpack_filter.rules import COND_ELSE, COND_R_OR_SR, COND_SSR, RULE_ACTION, RULE_CONDITION
    from engines.challenges.backpack_filter.session import BackpackFilterSession
    from engines.challenges.fix_functions.rules import CORRECT_CHOICES
    from engines.challenges.fix_functions.session import FixFunctionsSession
    from engines.challenges.loop_sum.session import LoopSumSession
    from engines.challenges.loop_sum.content import LOOP_SUM_VARIANT
    from engines.data.datasets import ACTION_KEEP, ACTION_LOCK_SSR, ACTION_SELL

    DJ_SNAPSHOT_DIR = os.environ["DJ_SNAPSHOT_DIR"]
    DJ_SNAPSHOT_LANGUAGE = os.environ["DJ_SNAPSHOT_LANGUAGE"] or None
    ## Tempo para a tela terminar de entrar (dj_toast_fade leva 0,22 s)
    DJ_SNAPSHOT_SETTLE_SECONDS = 0.5

    DJ_CORRECT_FILTER_RULES = ((COND_SSR, ACTION_LOCK_SSR), (COND_R_OR_SR, ACTION_KEEP), (COND_ELSE, ACTION_SELL))

    def dj_solve(session):
        """Deixa o rascunho da Session na resposta certa."""
        if isinstance(session, BackpackFilterSession):
            for rule, (condition, action) in zip(session.rules, DJ_CORRECT_FILTER_RULES):
                rule[RULE_CONDITION] = condition
                rule[RULE_ACTION] = action
        elif isinstance(session, LoopSumSession):
            session.draft = dict(LOOP_SUM_VARIANT.correct_draft)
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
        """Pendente, erro (rascunho inicial testado), dica 3 e sucesso; no desafio 3, também o seletor aberto."""
        screen_name = screen_for_challenge(challenge_id)
        language = get_active_language()
        renpy.show_screen(screen_name, challenge_id=challenge_id)
        dj_shot(prefix + "_1_pendente")
        session = renpy.get_screen(screen_name).scope["session"]
        session.run_tests(language)
        dj_shot(prefix + "_2_erro")
        if isinstance(session, FixFunctionsSession):
            session.toggle_line_picker(next(line.line_id for line in session.code_lines() if line.is_editable))
            dj_shot(prefix + "_2_erro_seletor")
            session.close_line_picker()
        for _tier in range(SCAFFOLD_HINT_TIER + 1):
            session.request_hint(language)
        dj_shot(prefix + "_3_dica")
        dj_solve(session)
        session.run_tests(language)
        if not session.can_complete:
            raise Exception("A resposta certa não passou em " + challenge_id)
        dj_shot(prefix + "_4_sucesso")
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
    python:
        for dj_number, dj_challenge_id in enumerate(CH00_TRIO_CHALLENGE_IDS, 1):
            dj_shoot_mission("1{}_cartao_missao".format(dj_number), dj_challenge_id)
            dj_shoot_challenge("2{}_desafio".format(dj_number), dj_challenge_id)
        for dj_number, dj_note_id in enumerate((CH00_NOTE_ALGO, CH00_NOTE_LOOP, CH00_NOTE_TESTING), 1):
            unlock_note(dj_note_id)
            dj_shoot_guide("3{}_guia_manga".format(dj_number), dj_note_id)

    ## Um desafio em cada Rank: mostra as 3 cores e o botão de replay
    $ challenge_mastery = {dj_id: {"rank": dj_rank, "affinity_awarded": 0} for dj_id, dj_rank in zip(CH00_TRIO_CHALLENGE_IDS, (RANK_S, RANK_A, RANK_B))}
    $ affinity_points[CH00_MENTOR_YARA] = 3
    $ persistent.dj_training_unlocked = True
    python:
        for dj_number, dj_tab in enumerate((DJ_TAB_CONCEPTS, DJ_TAB_BONDS, DJ_TAB_CHALLENGES), 1):
            dj_shoot_screen("4{}_caderno_{}".format(dj_number, dj_tab), "notebook_glossary", initial_tab=dj_tab)
        dj_shoot_screen("50_menu_desafios", "dj_training_menu")
        dj_shoot_screen("60_card_final", "chapter_end_card", chapter_title=CH00_TITLE, challenge_ids=CH00_TRIO_CHALLENGE_IDS)
        challenge_mastery = {dj_id: {"rank": RANK_S, "affinity_awarded": 2} for dj_id in CH00_TRIO_CHALLENGE_IDS}
        dj_shoot_screen("61_card_final_tudo_s", "chapter_end_card", chapter_title=CH00_TITLE, challenge_ids=CH00_TRIO_CHALLENGE_IDS)
    $ renpy.quit()
