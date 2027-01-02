## Roda de perguntas: a lista volta depois de cada resposta, e a saída é sempre o último botão.
## Uso no capítulo: `define` um QuestionWheel e `call dj_ask_questions("nome_da_roda", <texto da saída>)`.
## Spec: openspec/changes/add-question-wheel/proposal.md

init -1 python:
    from engines.story.question_wheel import Question, QuestionWheel, with_asked

    DJ_HISTORY_CHOICE = "choice"
    DJ_QUESTIONS_DONE = "questions_done"

    def dj_record_choice(caption):
        """Guarda no Histórico a opção que o jogador escolheu ou a pergunta que ele fez."""
        mc.add_history(DJ_HISTORY_CHOICE, player_name, renpy.substitute(caption))

    def dj_stop_skipping():
        """Para o avanço rápido, se o jogador pediu. `renpy.choice_for_skipping` também gravaria um save."""
        if not preferences.skip_after_choices:
            config.skipping = None

    def menu(items, **kwargs):
        """Todo `menu:` do jogo passa por aqui: registra a escolhida e, com o chat aberto, responde por ele."""
        if dj_chat_channel:
            kwargs["screen"] = DJ_CHAT_REPLY_SCREEN
        chosen = renpy.display_menu(items, **kwargs)
        for caption, choice in items:
            if choice is not None and getattr(choice, "value", choice) == chosen:
                dj_record_choice(caption)
                dj_post_reply(caption, choice)
                break
        return chosen

## Não usa `menu:`, então perguntar não gera save automático.
label dj_ask_questions(wheel_name, exit_caption, hidden_ids=()):
    while True:
        $ dj_stop_skipping()
        call screen dj_question_wheel(wheel_name, exit_caption, hidden_ids)
        if _return == DJ_QUESTIONS_DONE:
            $ dj_record_choice(exit_caption)
            return
        $ dj_record_choice(getattr(store, wheel_name).question(_return).caption)
        $ dj_questions_asked = with_asked(dj_questions_asked, wheel_name, _return)
        call expression getattr(store, wheel_name).question(_return).answer_label from dj_after_answer

define DJ_WHEEL_MARGIN = 60
## O espaço livre à esquerda da janela do NekoSlack
define DJ_WHEEL_CHAT_WIDTH = DJ_CHAT_POS[0] - 2 * DJ_WHEEL_MARGIN

screen dj_question_wheel(wheel_name, exit_caption, hidden_ids=()):
    $ rows = getattr(store, wheel_name).rows(dj_questions_asked.get(wheel_name, []), hidden_ids)

    vbox:
        ## À direita: quem responde fica à esquerda (`at left`), com o rosto livre.
        ## Com o NekoSlack aberto, a direita é do chat: a roda passa para a esquerda.
        xalign (0.0 if dj_chat_channel else 1.0)
        xoffset (DJ_WHEEL_MARGIN if dj_chat_channel else -DJ_WHEEL_MARGIN)
        yalign 0.40
        spacing 14

        for row in rows:
            button:
                style "dj_question_button"
                xsize (DJ_WHEEL_CHAT_WIDTH if dj_chat_channel else gui.choice_button_width)
                action Return(row.question.question_id)
                if row.is_asked:
                    alt renpy.substitute(_("[row.question.caption!t] Já perguntei."), {"row": row})

                hbox:
                    spacing 16
                    text ("✓" if row.is_asked else "?") font gui.name_text_font size 28 min_width 28 color (DJ_CYAN_DEEP if row.is_asked else DJ_PINK_DEEP) yalign 0.5
                    text dj_dialogue_filter(renpy.substitute(__(row.question.caption))) font gui.text_font size 29 color DJ_INK yalign 0.5 substitute False

        button:
            style "dj_question_button"
            xsize (DJ_WHEEL_CHAT_WIDTH if dj_chat_channel else gui.choice_button_width)
            background dj_accent_box(DJ_INK, DJ_INK, DJ_GOLD, border=3, accent_width=10)
            hover_background dj_accent_box(DJ_INK, DJ_CYAN, DJ_CYAN, border=3, accent_width=10)
            action Return(DJ_QUESTIONS_DONE)

            hbox:
                spacing 16
                text "►" font gui.name_text_font size 28 min_width 28 color DJ_GOLD yalign 0.5
                text "[exit_caption!t]" font gui.text_font size 29 color DJ_LIGHT_TEXT yalign 0.5

    use dj_floating_quick_menu

style dj_question_button is default:
    xsize gui.choice_button_width
    padding (42, 16, 32, 16)
    background dj_accent_box(DJ_PAPER_GLASS, DJ_INK, DJ_PINK_DEEP, border=3, accent_width=10)
    hover_background dj_accent_box(DJ_CYAN_PALE, DJ_CYAN_DEEP, DJ_CYAN_DEEP, border=3, accent_width=10)
