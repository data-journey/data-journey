## Linha das Preferências: rótulo, barra e (opcional) um botão ao lado, passado por `transclude`.
## Usada via `use` em `preferences` (game/screens.rpy).

define DJ_PREFERENCE_LABEL_WIDTH = 190
define DJ_PREFERENCE_BAR_WIDTH = 520
define DJ_PREFERENCE_ROW_HEIGHT = 56

screen dj_preference_bar(label_text, bar_value):
    ## Altura fixa: dentro do viewport a altura é livre, e a linha empurraria as outras para fora da tela.
    hbox:
        ysize DJ_PREFERENCE_ROW_HEIGHT
        spacing 24
        text label_text color DJ_LIGHT_TEXT min_width DJ_PREFERENCE_LABEL_WIDTH yalign 0.5
        ## Sem `alt` próprio o Ren'Py cola o nome em "barra" ("músicabarra") na leitura de tela.
        bar value bar_value alt (__(label_text) + ": ") xsize DJ_PREFERENCE_BAR_WIDTH yalign 0.5
        transclude
