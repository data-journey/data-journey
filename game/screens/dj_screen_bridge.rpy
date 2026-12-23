## Micro-Engine de Ponte UI <-> Motores Python (Data Journey)
## Garante que:
##   1. Nenhuma ação de Session Python puro vaze retorno não-None para call_screen (`DJInvoke`).
##   2. Todo painel Guia Mangá e todo desafio dos Arcos 0..6 rodem por um fluxo único,
##      seguro para Rollback/Save-Load e blindado contra payloads inválidos.

init -1 python:
    class DJInvoke(Action):
        """Action segura para invocar métodos de *Session sem vazar retorno para call_screen.

        No Ren'Py, `Function(fn)` retorna o valor devolvido por `fn` para `renpy.ui.interact()`,
        encerrando `call_screen` prematuramente caso `fn` retorne `bool`, `str` ou objetos.
        `DJInvoke` sempre executa o callback, atualiza a tela e retorna `None`.
        """

        def __init__(self, callback, *args, **kwargs):
            self.callback = callback
            self.args = args
            self.kwargs = kwargs

        def __call__(self):
            self.callback(*self.args, **self.kwargs)
            renpy.restart_interaction()
            return None

    from engines.core.contracts import read_failed_attempts, read_max_hint_tier

    def complete_replay_challenge(session):
        """Aplica pontuação anti-farm no replay de qualquer desafio e fecha só a sobreposição (nunca Return)."""
        if not session.can_complete:
            return
        payload = session.build_completion_payload()
        record_challenge_completion(
            payload["challenge_id"],
            session.engine.definition.effective_reward_mentors,
            read_max_hint_tier(payload),
            read_failed_attempts(payload),
        )
        renpy.hide_screen(screen_for_challenge(payload["challenge_id"]))

## Labels reutilizáveis da Micro-Engine (Arcos 0..6) ---------------------------

label dj_run_manga_panel(note_id):
    $ show_vn_hud = False
    call screen manga_panel(note_id=note_id, is_overlay=False)
    $ unlock_note(note_id)
    $ renpy.checkpoint()
    $ show_vn_hud = True
    return

## Modo treino: roda o desafio fora da história (aberto pelo menu "Desafios" via call_in_new_context).
## Grava só em persistent; os pontos entram em cada save depois, por sync_training_points.
label dj_training_run(challenge_id):
    $ dj_training_active = True
    $ _dj_payload = renpy.call_screen(screen_for_challenge(challenge_id), challenge_id=challenge_id, is_replay=False)
    $ dj_training_active = False
    if _dj_payload:
        $ dj_training_last_rank = record_training_completion(challenge_id, _dj_payload)
    return

label dj_run_challenge(challenge_id, mentor_id=None):
    $ show_vn_hud = False
    $ _dj_payload = renpy.call_screen(screen_for_challenge(challenge_id), challenge_id=challenge_id, is_replay=False)
    $ last_challenge_failed_attempts = read_failed_attempts(_dj_payload)
    $ _dj_targets = DEFAULT_REGISTRY.get(challenge_id).definition.effective_reward_mentors if DEFAULT_REGISTRY.has(challenge_id) else mentor_id
    $ last_challenge_rank, last_challenge_delta = record_challenge_completion(challenge_id, _dj_targets, read_max_hint_tier(_dj_payload), last_challenge_failed_attempts)
    $ renpy.checkpoint()
    ## Impede voltar para antes da conclusão e refazer o desafio com o contador de dicas zerado (GAP-A2).
    $ renpy.block_rollback()
    $ show_vn_hud = True
    return
