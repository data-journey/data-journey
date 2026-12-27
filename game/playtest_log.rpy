## Log de tempo do playtest (G3A-Q3): só com `config.developer`, fora do bundle (ver build.classify em options.rpy).
## Grava 1 arquivo por sessão em playtest-logs/ (fora do git). Regras em game/engines/playtest/timeline.py.

define DJ_PLAYTEST_LOG_DIR = "playtest-logs"

init python:
    import os
    import time
    from engines.playtest.timeline import PlaytestTimeline

    def write_playtest_report(started_at, report):
        """Regrava o relatório da sessão; fora do modo desenvolvedor não escreve nada."""
        if not config.developer:
            return
        folder = os.path.join(config.basedir, DJ_PLAYTEST_LOG_DIR)
        os.makedirs(folder, exist_ok=True)
        file_name = time.strftime("sessao-%Y%m%d-%H%M%S.md", time.localtime(started_at))
        with open(os.path.join(folder, file_name), "w", encoding="utf-8") as report_file:
            report_file.write(report)

    dj_playtest = PlaytestTimeline(time.time, write_playtest_report)

    def resume_playtest_log():
        """Save aberto depois de fechar o jogo: o log recomeça daqui, num arquivo novo."""
        dj_playtest.resume_session(dj_active_session.engine.definition.challenge_id if dj_active_session else None)

    config.after_load_callbacks.append(resume_playtest_log)
