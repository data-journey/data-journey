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

    class DJNoPlaytestLog(object):
        """Log de playtest mudo: é o que o bundle usa. Em desenvolvimento, playtest_log.rpy o substitui."""

        def start_chapter(self, first_beat):
            pass

        def start_beat(self, beat):
            pass

        def finish_chapter(self):
            pass

        def start_challenge(self, challenge_id):
            pass

        def finish_challenge(self, challenge_id, max_hint_tier, failed_attempts):
            pass

    dj_playtest = DJNoPlaytestLog()

    from engines.core.contracts import PAYLOAD_CHALLENGE_ID, read_failed_attempts, read_max_hint_tier

    def complete_replay_challenge(session):
        """Aplica pontuação anti-farm no replay de qualquer desafio e fecha só a sobreposição (nunca Return)."""
        if not session.can_complete:
            return
        payload = session.build_completion_payload()
        record_challenge_completion(
            payload[PAYLOAD_CHALLENGE_ID],
            session.engine.definition.effective_reward_mentors,
            read_max_hint_tier(payload),
            read_failed_attempts(payload),
        )
        ## Sem isto, salvar no card final e carregar desfaria o Rank e os pontos do replay. Só no card final: ele
        ## vem logo depois de um checkpoint. Com o Caderno aberto no meio de uma cena, o load repetiria os
        ## statements desde a última fala com os dados mantidos, e um `add_affinity` pagaria duas vezes.
        if renpy.get_screen("chapter_end_card"):
            renpy.retain_after_load()
        renpy.hide_screen(screen_for_challenge(payload[PAYLOAD_CHALLENGE_ID]))

## Esc / clique direito nas telas que o jogador não pode fechar: Salvar e Preferências continuam à mão (G3A-U5).
define DJ_OPEN_GAME_MENU = ShowMenu("save")

## Labels reutilizáveis da Micro-Engine (Arcos 0..6) ---------------------------
## Todo `call` destes labels no capítulo leva `from after_<id>`: é o ponto de volta que sobrevive a uma versão nova.

## Saves de versões sem o `from` não acham o ponto de volta: a história segue logo depois do último Guia ou desafio.
define config.return_not_found_label = "dj_resume_old_save"

label dj_resume_old_save:
    $ renpy.set_return_stack([])
    if renpy.has_label("after_" + dj_last_step):
        jump expression "after_" + dj_last_step
    return

label dj_run_manga_panel(note_id):
    $ show_vn_hud = False
    call screen manga_panel(note_id=note_id, is_overlay=False)
    $ unlock_note(note_id)
    $ dj_last_step = note_id
    $ renpy.checkpoint()
    $ show_vn_hud = True
    return

## Modo treino: roda o desafio fora da história (aberto pelo menu "Desafios" via call_in_new_context).
## Grava só em persistent; os pontos entram em cada save depois, por sync_training_points.
label dj_training_run(challenge_id):
    $ dj_training_active = True
    $ dj_play_bgm(DJ_BGM_CHALLENGE)
    $ _dj_payload = renpy.call_screen(screen_for_challenge(challenge_id), challenge_id=challenge_id, is_replay=False)
    $ dj_training_active = False
    $ dj_play_bgm(dj_scene_bgm)
    if _dj_payload:
        $ dj_training_last_rank = record_training_completion(challenge_id, _dj_payload)
    return

label dj_run_challenge(challenge_id, mentor_id=None):
    $ show_vn_hud = False
    $ dj_playtest.start_challenge(challenge_id)
    $ dj_was_silent = dj_bgm_silenced
    $ dj_play_bgm(DJ_BGM_CHALLENGE)
    $ dj_active_session = create_challenge_session(challenge_id)
    ## O load recomeça no último checkpoint com os dados mantidos (rascunho, dicas, cartão lido).
    ## O checkpoint tem que ficar aqui: antes disso, o load repetiria o label sem os argumentos.
    $ renpy.checkpoint()
    $ renpy.retain_after_load()
    $ _dj_payload = renpy.call_screen(screen_for_challenge(challenge_id), challenge_id=challenge_id, is_replay=False)
    $ dj_active_session = None
    $ dj_last_step = challenge_id
    $ dj_leave_challenge_bgm()
    $ last_challenge_failed_attempts = read_failed_attempts(_dj_payload)
    $ dj_playtest.finish_challenge(challenge_id, read_max_hint_tier(_dj_payload), last_challenge_failed_attempts)
    $ _dj_targets = DEFAULT_REGISTRY.get(challenge_id).definition.effective_reward_mentors if DEFAULT_REGISTRY.has(challenge_id) else mentor_id
    $ last_challenge_rank, last_challenge_delta = record_challenge_completion(challenge_id, _dj_targets, read_max_hint_tier(_dj_payload), last_challenge_failed_attempts)
    $ renpy.checkpoint()
    ## Impede voltar para antes da conclusão e refazer o desafio com o contador de dicas zerado (GAP-A2).
    $ renpy.block_rollback()
    $ show_vn_hud = True
    return
