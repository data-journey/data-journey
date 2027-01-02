## Música e efeitos sonoros: caminhos, volumes e os helpers que tocam cada um.
## Música: trilhas provisórias de `python tools/make_bgm.py`; para trocar, ponha outro .ogg no mesmo caminho.
## Sem o arquivo, aquele trecho fica em silêncio.
## Efeitos: gerados por `python tools/make_sfx.py`. Todo arquivo de áudio precisa estar no CREDITS.md.
## Spec: openspec/specs/manga-assets-pipeline/spec.md

## Antes dos estilos de botão (screens.rpy, offset -1), que usam DJ_SFX_CLICK
init offset = -2

define DJ_BGM_OFFICE = "audio/bgm/office_slice_of_life.ogg"
define DJ_BGM_CHALLENGE = "audio/bgm/challenge_focus.ogg"
define DJ_BGM_NIGHT = "audio/bgm/quiet_night.ogg"
define DJ_BGM_INCIDENT = "audio/bgm/friday_incident.ogg"
define DJ_BGM_FADE_SECONDS = 1.0

define DJ_SFX_CLICK = "audio/sfx/click.ogg"
define DJ_SFX_PASS = "audio/sfx/pass.ogg"
define DJ_SFX_FAIL = "audio/sfx/fail.ogg"
define DJ_SFX_ALERT = "audio/sfx/alert.ogg"
define DJ_SFX_AFFINITY = "audio/sfx/affinity.ogg"
define DJ_SFX_CHAT = "audio/sfx/chat_message.ogg"
define DJ_SFX_ELEVATOR = "audio/sfx/elevator_ding.ogg"
## Toca em loop, junto com a música (dj_play_ambience)
define DJ_AMBIENCE_RAIN = "audio/sfx/soft_rain.ogg"

## Volume da música na primeira vez que o jogo abre: abaixo dos efeitos, para não brigar com a leitura.
## O controle é em decibéis: 0.75 toca a cerca de um terço da força do arquivo.
define config.default_music_volume = 0.75

define config.main_menu_music = DJ_BGM_OFFICE if renpy.loadable(DJ_BGM_OFFICE) else None
define config.main_menu_music_fadein = DJ_BGM_FADE_SECONDS

init python:
    renpy.music.register_channel("ambience", mixer="sfx", loop=True)

    def dj_play_bgm(track):
        """Troca a música com fade. Sem o arquivo, silêncio: a faixa anterior não vaza para a cena errada."""
        global dj_bgm_silenced, dj_scene_bgm
        dj_bgm_silenced = False
        if track != DJ_BGM_CHALLENGE:
            dj_scene_bgm = track
        if not renpy.loadable(track):
            dj_stop_bgm()
            return
        renpy.music.play(track, if_changed=True, fadeout=DJ_BGM_FADE_SECONDS, fadein=DJ_BGM_FADE_SECONDS)

    def dj_stop_bgm():
        renpy.music.stop(fadeout=DJ_BGM_FADE_SECONDS)

    def dj_silence_bgm():
        """Silêncio de cena: fica no save, para o load não religar a música no meio dele."""
        global dj_bgm_silenced
        dj_bgm_silenced = True
        dj_stop_bgm()

    def dj_leave_challenge_bgm():
        """Fim do desafio: volta a música da cena, ou o silêncio, se a cena estava em silêncio."""
        if dj_was_silent:
            dj_silence_bgm()
        else:
            dj_play_bgm(dj_scene_bgm)

    def dj_play_ambience(track):
        """Som de fundo do lugar (chuva), em loop, até dj_stop_ambience."""
        if renpy.loadable(track):
            renpy.music.play(track, channel="ambience", if_changed=True, fadein=DJ_BGM_FADE_SECONDS)

    def dj_stop_ambience():
        renpy.music.stop(channel="ambience", fadeout=DJ_BGM_FADE_SECONDS)

    def dj_has_audio(folder):
        """True se a pasta de áudio tem algum .ogg: controle de volume sem som por trás não aparece."""
        prefix = "audio/{}/".format(folder)
        return any(path.startswith(prefix) and path.endswith(".ogg") for path in renpy.list_files())

    def dj_play_sfx(effect):
        """Toca um efeito curto (o clique dos botões vem de `activate_sound`, nos estilos)."""
        if renpy.loadable(effect):
            renpy.sound.play(effect)

    def dj_run_challenge_tests(session, language):
        """Roda os testes do desafio e toca acerto ou erro; com o leitor de tela ligado, também fala o placar."""
        result = session.run_tests(language)
        dj_play_sfx(DJ_SFX_PASS if result.passed else DJ_SFX_FAIL)
        dj_announce_result(session, language)
