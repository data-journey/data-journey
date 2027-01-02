## Sonda de `tools/autopilot.py`: entra só na cópia temporária do jogo, nunca em game/.
## Joga do episódio pedido até o fim do conteúdo, sem pessoa: responde menus, rodas e desafios e anota cada fala.

define config.label_overrides = {"start": "dj_autopilot"}

label main_menu:
    return

init 999 python:
    import os
    from itertools import product

    DJ_AUTOPILOT_DIR = os.environ["DJ_AUTOPILOT_DIR"]
    DJ_AUTOPILOT_ROUTE = int(os.environ["DJ_AUTOPILOT_ROUTE"])
    DJ_AUTOPILOT_START = os.environ["DJ_AUTOPILOT_START"]
    DJ_AUTOPILOT_LOG = os.path.join(DJ_AUTOPILOT_DIR, "percurso_{}.txt".format(DJ_AUTOPILOT_ROUTE))
    ## Imagens novas de conferir em cena: uma foto na primeira fala em que cada uma aparece
    DJ_AUTOPILOT_PHOTO_TAGS = ("cg", "projector", "world_map_floor", "tape_arc", "pizza_lid_marked", "lobby_player_line")
    DJ_AUTOPILOT_SETTLE_SECONDS = 0.3
    DJ_AUTOPILOT_LOOP_SECONDS = 60
    dj_autopilot_photos = set()

    def dj_autopilot_note(text):
        with open(DJ_AUTOPILOT_LOG, "a", encoding="utf-8") as log:
            log.write("{} | {} | {}\n".format(dj_episode_id, " ".join(renpy.get_attributes("bg") or ()), text))

    def dj_autopilot_photo(who, what):
        """Fotografa a fala se ela é a primeira com alguma das imagens de conferir."""
        for tag in DJ_AUTOPILOT_PHOTO_TAGS:
            name = "_".join((dj_episode_id, tag) + (renpy.get_attributes(tag) or ()))
            if not renpy.showing(tag) or name in dj_autopilot_photos:
                continue
            dj_autopilot_photos.add(name)
            renpy.show_screen("say", who=who, what=what)
            ui.timer(DJ_AUTOPILOT_SETTLE_SECONDS, action=Return(True))
            ui.interact()
            renpy.screenshot(os.path.join(DJ_AUTOPILOT_DIR, "{}_{}.png".format(DJ_AUTOPILOT_ROUTE, name)))
            renpy.hide_screen("say")

    def dj_autopilot_say(who, what, *args, **kwargs):
        renpy.not_infinite_loop(DJ_AUTOPILOT_LOOP_SECONDS)
        dj_autopilot_note("{}: {}".format(who or "-", what))
        dj_autopilot_photo(who, what)

    def dj_autopilot_menu(items, *args, **kwargs):
        """Cada percurso segue uma coluna das opções."""
        caption, choose = items[DJ_AUTOPILOT_ROUTE % len(items)][:2]
        dj_autopilot_note("> " + caption)
        return choose()

    def dj_autopilot_solve(challenge_id):
        """Entrega o desafio pelos blocos: testa as combinações até a certa."""
        session = create_challenge_session(challenge_id)
        session.switch_mode()
        lines = [line.line_id for line in session.code_lines() if line.is_editable]
        options = [[option.token for option in session.line_options(line_id)] for line_id in lines]
        for tokens in product(*options):
            renpy.not_infinite_loop(DJ_AUTOPILOT_LOOP_SECONDS)
            for line_id, token in zip(lines, tokens):
                session.choose_line_option(line_id, token)
            session.run_tests(get_active_language())
            if session.can_complete:
                dj_autopilot_note("DESAFIO " + challenge_id)
                return session.build_completion_payload()
        raise Exception("Nenhum bloco passa em " + challenge_id)

    def dj_autopilot_question(wheel_name, exit_caption, hidden_ids=()):
        """Faz todas as perguntas da roda, uma por vez, e sai."""
        for row in getattr(store, wheel_name).rows(dj_questions_asked.get(wheel_name, []), hidden_ids):
            if not row.is_asked:
                return row.question.question_id
        return DJ_QUESTIONS_DONE

    def dj_autopilot_screen(screen_name, *args, **kwargs):
        if "challenge_id" in kwargs:
            return dj_autopilot_solve(kwargs["challenge_id"])
        if screen_name == "dj_question_wheel":
            return dj_autopilot_question(*args)
        if screen_name == "dj_free_time":
            return DJ_AUTOPILOT_ROUTE % len(getattr(store, args[1]))
        if screen_name == "dj_episode_opening":
            dj_autopilot_note("=== {} | convites: {} | Yara {} Lia {}".format(
                dj_episode_id, available_bond_events, affinity_points[CH00_MENTOR_YARA], affinity_points[CH00_MENTOR_LIA]))
        return True

    def dj_autopilot_crash(traceback_exception):
        """O Ren'Py já gravou o traceback.txt. Sem pessoa para fechar a janela de erro, sai."""
        os._exit(1)

    config.exception_handler = dj_autopilot_crash
    renpy.character.display_say = dj_autopilot_say
    renpy.call_screen = dj_autopilot_screen
    store.menu = dj_autopilot_menu

label dj_autopilot:
    $ persistent.reduce_motion = True
    $ _preferences.transitions = 0
    $ player_name = "Ren"
    $ known_mentors = [CH00_MENTOR_YARA, CH00_MENTOR_LIA]
    $ ch01_function_name = CH01_FUNCTION_COUNT
    $ available_bond_events = ["lia_bond_1", "yara_bond_1", "lia_bond_2", "yara_bond_2"]
    call expression DJ_AUTOPILOT_START from dj_after_autopilot
    $ dj_autopilot_note("FIM")
    $ renpy.quit()
