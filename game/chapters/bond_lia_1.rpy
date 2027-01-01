## Bond Event Lia 1 — Pizza fria é um prato que se come sozinha
## Texto: openspec/specs/story-script/dialogue/bond-lia-1.md. O convite pode vir em qualquer tempo livre a partir do 1.4,
## e a cena toca no fim do episódio: por isso ela não cita o dia da semana.

label lia_bond_1_invite:
    show lia neutral
    "Viro as costas e ouço uma batidinha. É ela, com a unha num copo."
    show lia grin
    lia "Mais tarde tem pizza de ontem na copa! Geladinha! Vem?"
    mc "Por que você não esquenta?"
    show lia excited
    lia "Vem que eu defendo a minha tese!"

    menu:
        "Vou. Eu levo guardanapo.":
            show lia grin
            lia "Guardanapo! Olha a cerimônia!"
            return True
        "Hoje não dá.":
            show lia neutral
            lia "Tranquilo! Ela já tá fria. Não tem como piorar."
            return False

label lia_bond_1:
    $ renpy.dynamic("lia_told_forum")
    $ lia_told_forum = has_reached("ch02_ep7", dj_episode_id, EPISODES)
    scene bg pixelneko_break_room_dim with dissolve
    $ dj_play_bgm(DJ_BGM_NIGHT)
    "A copa está com as luzes apagadas. Quem ilumina é a geladeira aberta."
    show lia neutral at center with dissolve
    "A Lia tira de lá uma caixa de pizza e encosta as costas da mão na tampa, como quem mede febre."
    show lia excited
    lia "Gelada! Perfeita!"
    mc "O micro-ondas é ali."
    show lia explaining
    lia "Quente ela te distrai! É queijo puxando, é vapor, é emoção! Fria, você descobre quem ela é!"
    "Mordo. Descubro quem ela é. Ela é dura."

    menu:
        "Sincera.":
            show lia grin
            lia "Viu?! Nenhuma pizza quente te falou a verdade desse jeito!"
        "Tem gosto de segunda-feira.":
            show lia grin
            lia "Segunda-feira com orégano! É outra segunda-feira!"
        "Mastigar em silêncio.":
            "Demora. Ela espera, com o queixo na mão, como quem assiste a um download."
            lia "Noventa e nove por cento... agora vai."

    show lia grin
    lia "Pizza fria é um prato que se come sozinha!"
    mc "Eu tô aqui."
    show lia neutral
    lia "...É. Tem um primeiro teste pra tudo."
    if lia_told_forum:
        mc "Você me contou do fórum. Não contou o dia seguinte."
    else:
        mc "Aquele relatório que eu consertei no Open House. De onde ele veio?"
    "Ela para de mastigar. Olha a minha fatia."
    lia "Quantas azeitonas você tem?"
    "Quatro. Ponho a primeira na frente dela."
    if lia_told_forum:
        show lia explaining
        lia "A Yara ia ler às nove. Eu cheguei às sete e meia! Eu nunca cheguei às sete e meia!"
        "Segunda azeitona."
        show lia panic
        lia "Ela leu sentada! Inteiro! Eu contei os azulejos daqui! São noventa e dois!"
        "Terceira."
        show lia neutral
        lia "E aí ela levantou."
        mc "E disse o quê?"
    else:
        show lia explaining
        lia "Era noite de entrega. Tava tudo pronto, menos a parte que fazia funcionar."
        "Segunda azeitona."
        show lia panic
        lia "Faltavam quarenta minutos! Nada rodava! Eu já tava conversando com a cafeteira, e ela me dando razão!"
        "Terceira."
        show lia neutral
        lia "E aí rodou."
        mc "Rodou como?"
    "Ela pega a última azeitona do meu prato e estende pra mim, como se fosse dela."
    show lia grin
    lia "Foi UMA noite! Uma! Tem gente que faz coisa pior numa noite, tem gente que corta a própria franja!"
    "Eu não pego a azeitona. Ela fica com a mão no ar."
    show lia neutral
    if lia_told_forum:
        lia "'Funciona.' Eu agradeci."
    else:
        lia "No dia seguinte a Yara leu e falou 'funciona'. Eu agradeci."
    lia "Da Yara, 'funciona' é tipo carta de amor. E eu fiquei achando que a carta era pra outra pessoa, sabe?"
    show lia grin
    lia "Essa é a parte engraçada!"
    "Ela ri. A geladeira ri junto, um pouco, e para.{w=0.5} Aí é só ela."
    "Empurro a azeitona de volta pro lado dela da mesa."
    show lia neutral
    if lia_told_forum:
        "Ela passa a unha na marca que o gato deixou no notebook. Começa uma palavra.{w=0.5} Desiste."
    else:
        "Ela mexe no gato descolado do notebook. Começa uma palavra.{w=0.5} Desiste."
    show lia excited
    lia "Mas e franja, hein? Você teria coragem de cortar a sua?"

    menu:
        "Já cortei. Tem foto.":
            lia "MOSTRA!"
            "Ela olha a foto por muito tempo. Aproxima. Vira o celular de lado."
            show lia neutral
            lia "Ficou torta pros dois lados. Isso é técnica."
        "Só com você segurando a tesoura.":
            show lia panic
            lia "Eu?! Com tesoura?! Você já viu o que eu faço com fita!"
            "Ela esconde as duas mãos embaixo da mesa. Uma volta logo, pra buscar pizza."
        "Não. E você mudou de assunto.":
            show lia neutral
            lia "Mudei."
            "Ela diz isso pra azeitona."
            mc "Tá bom. Ela espera."

    show lia neutral
    if lia_told_forum:
        "A carta fica no meio da mesa, junto da pizza. Nenhum de nós dois abre."
    else:
        "O que falta contar fica no meio da mesa, junto da pizza. Nenhum de nós dois esbarra nele."
    mc "Daquele código eu já cuidei. Então me ensina um que seja teu."
    "Ela me olha como se eu tivesse pedido o copo dela emprestado. O preferido."
    lia "...Tá. Mas a pizza esquenta, que esse vai demorar."
    mc "Quente ela não distraía?"
    show lia grin
    lia "Hoje pode."
    "O micro-ondas acende a outra metade da copa."
    return
