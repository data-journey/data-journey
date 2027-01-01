## Casa: hoje abre os Desafios de treino; a área de Estudos entra aqui quando existir.
## Spec: openspec/changes/archive/2026-12-31-add-city-map/proposal.md

screen dj_home():
    vbox:
        align (0.5, 0.42)
        spacing 18

        textbutton _("Refazer desafios"):
            style "dj_btn_primary"
            xsize 560
            action Show("dj_training_menu")

        textbutton _("Voltar ao mapa"):
            style "dj_btn_editorial"
            xsize 560
            action Return()
