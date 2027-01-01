## Bond Event Yara 2 — Em homologação
## Texto: openspec/specs/story-script/dialogue/bond-yara-2.md. O convite pode vir em qualquer tempo livre noturno a partir
## do 2.9, e a cena toca no fim do episódio: por isso ela não cita o dia da semana.

label yara_bond_2_invite:
    "Estou indo embora quando ela fala, sem virar."
    show yara neutral
    yara "Seu carregador ficou na sala de reunião."
    mc "Eu pego amanhã."
    yara "Amanhã a sala está reservada. Hoje, não. Eu vou estar lá mais tarde. Por outro motivo."

    menu:
        "Então eu passo lá mais tarde.":
            show yara blush
            yara "Pelo carregador."
            mc "Pelo carregador."
            return True
        "Hoje não dá.":
            show yara neutral
            yara "Ele fica na tomada."
            return False

label yara_bond_2:
    scene bg pixelneko_meeting_room_night with dissolve
    $ dj_play_bgm(DJ_BGM_NIGHT)
    "O andar já esvaziou. A porta da sala de reunião está encostada. Tem uma voz lá dentro. Uma só."
    show yara neutral at right with dissolve
    "A Yara está de pé, na frente de uma cadeira vazia. Fala com a cadeira."
    yara "Lia. A análise foi adequada."
    "A cadeira não reage."
    show yara sad
    yara "...Não."
    "No quadro branco, atrás dela, três frases. Todas riscadas com régua."
    on_screen "Bom trabalho na análise, Lia.\nLia, a análise foi adequada.\nLia: ok."
    "Embaixo, com um círculo em volta: 'Boa, Lia.'"
    "O chão range. Ela vira. Olha pra mim. Olha pro apagador. O apagador está longe demais."
    show yara shock
    yara "Seu carregador está ali."

    menu:
        "Você ensaiou.":
            show yara neutral
            yara "Testei."
            mc "Com uma cadeira."
            yara "Ela não interrompe."
        "Sentar na cadeira." (is_action=True):
            "Sento. Cruzo as mãos. Olho pra frente, como cadeira."
            show yara blush
            yara "...Você é mais difícil do que ela."
        "Pegar o carregador bem devagar." (is_action=True):
            "Enrolo o fio. Desenrolo. Enrolo de novo, com capricho. O quadro continua lá."
            show yara neutral
            yara "Pode perguntar."

    show yara explaining
    yara "Elogio é mudança em produção. Você sobe uma vez, e todo mundo usa. Eu testo antes."
    mc "E as riscadas?"
    yara "A primeira parece carta de demissão. A segunda parece exame de sangue. A terceira..."
    "Ela lê a terceira."
    show yara neutral
    yara "A terceira foi pior em voz alta."
    yara "Fiz três versões. Subi a menor. Menor quebra menos."
    "Ela tampa a caneta. Destampa. É a primeira vez que vejo ela fazer uma coisa sem motivo."
    show yara sad
    yara "Mas quebrou."
    mc "Quebrou o quê?"
    yara "Ela travou por quarenta segundos. Eu devo desculpa ou monitor novo?"

    menu:
        "Nenhum dos dois. Ela gostou.":
            show yara neutral
            yara "Como você sabe?"
            mc "Porque ela passou o resto do dia repetindo baixinho. Com a sua voz."
        "Você também contou os quarenta?":
            show yara blush
            yara "Eu cronometro tudo."
            mc "Ela passou o resto do dia repetindo. Baixinho. Com a sua voz."
        "Ela contou pra cafeteira.":
            show yara shock
            yara "O quê?"
            mc "As duas palavras. O dia inteiro. Com a sua voz."

    show yara neutral
    "Ela fica quieta."
    yara "Com a minha voz."
    mc "Com fone e tudo. O fone era imaginário."
    "Ela vira pro quadro. Escolhe um canto vazio. Escreve uma palavra, pequena, do tamanho de um recado pra si mesma."
    on_screen "funcionou"
    show yara happy
    "Não comento o rosto dela. Ele dura pouco, e eu quero que dure."
    mc "E o meu? Tem rascunho?"
    show yara shock
    "A caneta para no ar."

    menu:
        "Pode ser um 'ok'. Eu aceito 'ok'.":
            show yara neutral
            yara "'Ok' foi reprovado. Está no quadro."
        "Não precisa ter.":
            show yara neutral
            yara "Não disse que não tinha."
        "Esperar." (is_action=True):
            "Espero. O projetor faz um barulhinho. Acho que ele também quer saber."

    "Ela pega o apagador e apaga o quadro inteiro. As três frases. O círculo. O 'funcionou'."
    "Apaga também um canto que já estava limpo. Passa duas vezes ali."
    show yara blush
    yara "...Em homologação. Não tem prazo."
    "Anoto o carregador como recuperado. O resto eu não anoto. Não vou precisar."
    "Ela apaga a luz. No corredor, anda meio passo mais devagar do que de costume. Dá pra acompanhar."
    return
