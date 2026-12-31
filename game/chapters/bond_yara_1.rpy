## Bond Event Yara 1 — O cobertor do servidor três
## Texto: openspec/specs/story-script/dialogue/bond-yara-1.md. O convite pode vir em qualquer tempo livre a partir do 1.9,
## e a cena toca no fim do episódio: por isso ela não cita o dia da semana.

label yara_bond_1_invite:
    "Já estou na porta quando ouço o clique de uma caneta. Duas vezes. É o jeito dela de chamar alguém."
    show yara neutral
    yara "Vou medir a sala de servidores mais tarde. À mão."
    mc "Isso é um convite?"
    show yara smug
    yara "É um aviso. Convite tem biscoito."

    menu:
        "Vou. Levo a mão.":
            show yara blush
            yara "Traz casaco."
            return True
        "Hoje não dá.":
            show yara neutral
            yara "O frio não vai a lugar nenhum."
            return False

label yara_bond_1:
    scene bg pixelneko_server_room with dissolve
    $ dj_play_bgm(DJ_BGM_OFFICE)
    "É a sala mais fria do prédio. As luzinhas piscam como uma cidade vista de avião."
    "Eu tremo com dignidade. Não funciona. Os dentes fazem barulho de teclado."
    show yara neutral at left with dissolve
    yara "Você não trouxe casaco."
    mc "Eu trouxe convicção."
    "Ela abre um armário de metal, tira um pano dobrado e joga em mim sem olhar. Acerta."
    "É um cobertor. Tem uma etiqueta costurada."
    on_screen "SERVIDOR 3"
    mc "Isso é do servidor três."
    yara "Ele não reclama."

    menu:
        "Diz a ele que eu devolvo.":
            show yara smug
            yara "Ele já anotou."
            "Uma luzinha pisca no servidor três. Prefiro acreditar que foi coincidência."
        "E você, não tá com frio?":
            show yara neutral
            yara "Não."
            "Ela fechou o zíper da jaqueta até o queixo. Quando percebe que eu vi, abre dois dedos."
        "Enrolar o cobertor na cabeça.":
            "Fico com cara de fantasma de baixo orçamento."
            show yara smug
            yara "Melhorou a acústica."

    "Sento no chão, encostado no rack. Ela senta do outro lado do corredor, com o notebook nos joelhos, e volta pro que estava fazendo."
    "Lê em voz baixa, com o dedo na tela. Demoro pra reconhecer. É a minha função."
    show yara explaining
    yara "`total` começa em zero. Para cada `player`..."
    mc "É a segunda vez que você lê isso hoje?"
    show yara neutral
    yara "Quarta vez."
    "Eu rio. São seis linhas. Dá pra ler no elevador, e sobra andar."
    "Ela não ri. Chega na última. Volta uma. Lê de novo. Só então fecha o arquivo."
    mc "Por que ler até o fim uma coisa tão pequena?"
    "A mão dela sobe pro fone. Para no meio do caminho.{w=0.5} Desce."
    yara "Código pequeno é o que ninguém lê."
    mc "Alguém deixou de ler um?"
    "Os ventiladores mudam de tom, todos juntos. Ela espera eles terminarem."
    yara "...Dobra em quatro. O servidor três é exigente."

    menu:
        "Dobrar em quatro e não perguntar mais nada.":
            "Dobro devagar. Alinho as pontas. Ela acompanha cada dobra, como quem confere linha por linha."
            show yara neutral
            yara "Obrigada."
            "Não era pelo cobertor."
        "Da próxima vez, eu leio com você.":
            show yara blush
            yara "São seis linhas. Não precisa de duas pessoas."
            "Ela demora três segundos."
            show yara neutral
            yara "...Então lê alto. Eu confiro."
        "Tá quantos graus aqui?":
            show yara neutral
            yara "Dezenove."
            "Ela responde rápido demais. Acho que é a primeira vez que alguém deixa ela mudar de assunto e segura a porta."

    yara "Amanhã você não vai lembrar disto. Vai lembrar que estava frio."
    mc "Eu vou lembrar que alguém leu as seis."
    "Ela apaga a luminária. No escuro, com as luzinhas verdes, não dá pra ver o rosto dela. Acho que foi por isso que ela apagou."
    "Guardo o cobertor no armário, em quatro. Procuro um segundo lá dentro.{w=0.4} Tem um cabo de rede e um pacote de bolacha."
    "Só existia um."
    "Olho pra trás. Ela está com as mãos escondidas nas mangas, medindo a temperatura de um servidor que já mediu."
    return
