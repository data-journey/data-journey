## Música e efeitos sonoros: caminhos, volumes e os helpers que tocam cada um.
## Música: basta colocar o .ogg no caminho abaixo; sem o arquivo, o jogo segue sem ela.
## Efeitos: gerados por `python tools/make_sfx.py`. Todo arquivo de áudio precisa estar no CREDITS.md.
## Spec: openspec/specs/manga-assets-pipeline/spec.md

## Antes dos estilos de botão (screens.rpy, offset -1), que usam DJ_SFX_CLICK
init offset = -2

define DJ_BGM_OFFICE = "audio/bgm/office_slice_of_life.ogg"
define DJ_BGM_CHALLENGE = "audio/bgm/challenge_focus.ogg"
define DJ_BGM_FADE_SECONDS = 1.0

define DJ_SFX_CLICK = "audio/sfx/click.ogg"
define DJ_SFX_PASS = "audio/sfx/pass.ogg"
define DJ_SFX_FAIL = "audio/sfx/fail.ogg"
define DJ_SFX_ALERT = "audio/sfx/alert.ogg"
define DJ_SFX_AFFINITY = "audio/sfx/affinity.ogg"

## Volume da música na primeira vez que o jogo abre: abaixo dos efeitos, para não brigar com a leitura.
## O controle é em decibéis: 0.75 toca a cerca de um terço da força do arquivo.
define config.default_music_volume = 0.75

define config.main_menu_music = DJ_BGM_OFFICE if renpy.loadable(DJ_BGM_OFFICE) else None
define config.main_menu_music_fadein = DJ_BGM_FADE_SECONDS

init python:
    def dj_play_bgm(track):
        """Troca a música com fade. Se já é a que toca, ou se o arquivo não existe, deixa como está."""
        if renpy.loadable(track):
            renpy.music.play(track, if_changed=True, fadeout=DJ_BGM_FADE_SECONDS, fadein=DJ_BGM_FADE_SECONDS)

    def dj_play_sfx(effect):
        """Toca um efeito curto (o clique dos botões vem de `activate_sound`, nos estilos)."""
        if renpy.loadable(effect):
            renpy.sound.play(effect)

    def dj_run_challenge_tests(session, language):
        """Roda os testes do desafio e toca acerto ou erro."""
        result = session.run_tests(language)
        dj_play_sfx(DJ_SFX_PASS if result.passed else DJ_SFX_FAIL)
