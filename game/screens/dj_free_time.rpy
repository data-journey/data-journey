## Tempo livre: 2 cartões, um por lugar, e a ★ de quem tem um Bond Event esperando.
## Uso no capítulo: `define` uma lista com 2 FreeTimePlace, `call dj_spend_free_time(<título>, "nome_da_lista")`
## e, no fim do episódio, `call dj_play_bond_event`. O convite de cada evento é o label `<evento>_invite`.
## Spec: openspec/changes/add-free-time/proposal.md

init -1 python:
    from engines.story.free_time import FreeTimePlace, bond_invite, has_reached, next_bond_event

    DJ_BOND_INVITE_LABEL = "{}_invite"

    def dj_waiting_invite(mentor_id):
        """O Bond Event que esta mentora convida hoje, ou None. Evento ainda sem cena escrita fica na fila."""
        if dj_bond_tonight:
            return None
        waiting = next_bond_event(mentor_id, available_bond_events, completed_bond_events)
        event_id = bond_invite(waiting, dj_episode_id, EPISODES)
        if event_id and renpy.has_label(event_id) and renpy.has_label(DJ_BOND_INVITE_LABEL.format(event_id)):
            return event_id
        return None

    def dj_complete_bond_event():
        """Tira da fila o evento desta noite, já visto."""
        global dj_bond_tonight
        if dj_bond_tonight in available_bond_events:
            available_bond_events.remove(dj_bond_tonight)
        if dj_bond_tonight not in completed_bond_events:
            completed_bond_events.append(dj_bond_tonight)
        dj_bond_tonight = ""

label dj_spend_free_time(title, places_name):
    $ renpy.dynamic("dj_free_time_choice", "dj_invite")
    $ dj_stop_skipping()
    call screen dj_free_time(title, places_name)
    $ dj_free_time_choice = _return
    $ dj_record_choice(getattr(store, places_name)[dj_free_time_choice].name)
    ## Decidido antes da cena: o convite só vem se a ★ estava no cartão.
    $ dj_invite = dj_waiting_invite(getattr(store, places_name)[dj_free_time_choice].mentor_id)
    call expression getattr(store, places_name)[dj_free_time_choice].scene_label from dj_after_free_time_scene
    if dj_invite:
        call expression DJ_BOND_INVITE_LABEL.format(dj_invite) from dj_after_bond_invite
        if _return:
            $ dj_bond_tonight = dj_invite
    return

label dj_play_bond_event:
    if dj_bond_tonight:
        call expression dj_bond_tonight from dj_after_bond_event
        $ dj_complete_bond_event()
    return

define DJ_FREE_TIME_CARD_SIZE = (520, 500)
define DJ_FREE_TIME_PORTRAIT_SIZE = (460, 300)

screen dj_free_time(title, places_name):
    vbox:
        align (0.5, 0.42)
        spacing 28

        frame:
            xalign 0.5
            background Solid(DJ_INK)
            padding (28, 12)
            text "[title!t]" font gui.name_text_font size 32 color DJ_GOLD

        hbox:
            xalign 0.5
            spacing 48

            for position, place in enumerate(getattr(store, places_name)):
                use dj_free_time_card(position, place)
