## Cartão de abertura do episódio (semana, dia, número e título) e o save automático feito nele.
## Uso: a primeira linha do episódio é `call dj_run_episode_opening("chNN_epN") from after_chNN_epN`.
## Spec: openspec/changes/add-episode-saves/proposal.md

init -1 python:
    from uuid import uuid4

    from engines.core.contracts import resolve_localized
    from engines.screenplay.episodes import EPISODES
    from engines.story.episodes import next_episode_id, save_label, save_metadata
    from engines.story.save_pages import AUTOMATIC_PAGES, EPISODE_PAGE, RECENT_SLOTS, next_page, previous_page, slot_to_replace

    ## O "_" inicial esconde este save provisório da lista e do botão Continuar.
    DJ_EPISODE_TEMPORARY_SLOT = "_episode"
    DJ_EPISODE_SAVE_DELAY = 0.3

    def dj_current_save_metadata():
        return save_metadata(dj_run_id, dj_episode_id, player_name)

    def dj_add_save_metadata(save_json):
        """Grava em todo save o episódio e o nome que a lista mostra."""
        save_json.update(dj_current_save_metadata())

    config.save_json_callbacks.append(dj_add_save_metadata)

    def dj_identify_run():
        """Dá um código à partida, uma vez só: repetir um episódio troca o save dela, e não o de outra."""
        global dj_run_id
        dj_run_id = dj_run_id or uuid4().hex

    def dj_episode_slot(position):
        return "{}-{}".format(EPISODE_PAGE, position)

    def dj_save_episode():
        """Salva no cartão de abertura. Disco cheio ou arquivo preso não podem parar a história."""
        try:
            renpy.take_screenshot()
            renpy.save(DJ_EPISODE_TEMPORARY_SLOT)
            dj_store_episode_save()
        except OSError as error:
            renpy.log("Save do episódio não gravado: {}".format(error))

    def dj_store_episode_save():
        """Põe o save já gravado na 1ª posição de "Episódios" e desce os anteriores."""
        saved = [renpy.slot_json(dj_episode_slot(position)) for position in range(1, RECENT_SLOTS + 1)]
        replaced = slot_to_replace(saved, dj_current_save_metadata())
        renpy.unlink_save(dj_episode_slot(replaced))
        for position in range(replaced - 1, 0, -1):
            renpy.rename_save(dj_episode_slot(position), dj_episode_slot(position + 1))
        renpy.rename_save(DJ_EPISODE_TEMPORARY_SLOT, dj_episode_slot(1))

    def dj_episode_save_text():
        """Confere no disco se o save deste cartão existe, para o texto nunca prometer o que não aconteceu."""
        saved = renpy.slot_json(dj_episode_slot(1)) or {}
        if all(saved.get(key) == value for key, value in dj_current_save_metadata().items()):
            return _("Salvo em Episódios.")
        return _("Não deu para salvar aqui. Use Salvar no menu (Esc).")

    def dj_next_episode_label(episode_id):
        """O próximo episódio; se ele ainda não existe nesta versão do jogo, o aviso de fim."""
        global dj_waiting_episode
        dj_waiting_episode = episode_id
        return episode_id if renpy.has_label(episode_id) else "dj_end_of_content"

define config.autosave_slots = RECENT_SLOTS

label dj_end_of_content:
    scene bg pixelneko_lobby with dissolve
    $ show_vn_hud = False
    $ renpy.checkpoint()
    $ renpy.force_autosave(take_screenshot=True, block=True)
    narrator "[DJ_END_OF_CONTENT_TEXT!t]"
    ## Save feito aqui, aberto numa versão que já tem o episódio seguinte: a história segue.
    ## Save da v0.2.1-alpha não guardava qual era: é o seguinte ao último episódio aberto.
    $ dj_waiting_episode = dj_waiting_episode or next_episode_id(dj_episode_id, EPISODES)
    if renpy.has_label(dj_waiting_episode):
        jump expression dj_waiting_episode
    return

define DJ_END_OF_CONTENT_TEXT = _("Fim do que já está pronto. O jogo salvou aqui, na página Automático: quando o próximo episódio sair, carregue e siga.")

label dj_run_episode_opening(episode_id):
    $ show_vn_hud = False
    $ dj_stop_skipping()
    $ dj_identify_run()
    $ dj_episode_id = episode_id
    $ dj_last_step = episode_id
    ## Convite aceito que não tocou no episódio anterior volta para a fila
    $ dj_bond_tonight = ""
    $ current_chapter_label = "EP. " + EPISODES[episode_id].code
    ## O load recomeça neste checkpoint: por isso o save feito no cartão volta para o cartão.
    $ renpy.checkpoint()
    call screen dj_episode_opening(episode_id)
    $ show_vn_hud = True
    return

screen dj_episode_opening(episode_id):
    modal True

    default has_tried_to_save = False
    $ episode = EPISODES[episode_id]
    $ active_lang = get_active_language()

    add Solid(DJ_INK)

    frame at (dj_row_static if persistent.reduce_motion else dj_toast_fade):
        align (0.5, 0.5)
        xsize 1180
        background dj_accent_box(DJ_PAPER, DJ_INK, DJ_PINK_DEEP, border=3, accent_width=12)
        padding (84, 64, 72, 56)

        vbox:
            spacing 26
            xfill True

            frame:
                background Solid(DJ_INK)
                padding (18, 8)
                text resolve_localized(episode.when, active_lang) font gui.name_text_font size 26 color DJ_GOLD substitute False

            text episode.code font gui.name_text_font size 110 color DJ_PINK_DEEP substitute False
            text resolve_localized(episode.title, active_lang) font gui.name_text_font size 54 color DJ_INK substitute False

            add Solid(DJ_INK) ysize 3

            side "l r":
                xfill True
                text (dj_episode_save_text() if has_tried_to_save else _("Salvando...")) size 24 color DJ_INK_MUTED yalign 0.5
                textbutton _("Começar"):
                    style "dj_btn_primary"
                    sensitive has_tried_to_save
                    action Return()

    ## Só dá para seguir depois da tentativa de salvar. O intervalo deixa o cartão aparecer na foto dele.
    if has_tried_to_save:
        key ["K_SPACE", "K_RETURN", "K_KP_ENTER"] action Return()
    else:
        timer DJ_EPISODE_SAVE_DELAY action [DJInvoke(dj_save_episode), SetScreenVariable("has_tried_to_save", True)]

    key "game_menu" activate_sound DJ_SFX_CLICK action DJ_OPEN_GAME_MENU
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
