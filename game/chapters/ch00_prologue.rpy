## Capítulo 0 — Prólogo: "Nunca Venda Seu SSR!" (Vertical Slice PT-BR — Edição Expandida 4 Escolhas)
## Specs:
##   - openspec/changes/bootstrap-chapter-0-prototype/specs/chapter-0-prologue/beat-sheet.md
##   - openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-prologue-script/spec.md
##   - openspec/changes/add-ch00-challenge-trio/specs/ch00-challenge-trio/spec.md (trio de desafios + pontes)
## Revisado com Voice Cards (Yara, Lia, MC), ritmo de 4 escolhas (~20 min com o trio) e Anti-AI-Slop Polish Pass.

init -1 python:
    from engines.challenges.backpack_filter.content import CHALLENGE_ID_CH00
    from engines.challenges.fix_functions.content import CHALLENGE_ID_FIX_FUNCTIONS
    from engines.challenges.loop_sum.content import CHALLENGE_ID_LOOP_SUM
    from engines.data.glossary_model import NOTE_ALGO_IF_ELSE, NOTE_LOOP_ACCUMULATOR, NOTE_TESTING

define CH00_NOTE_ALGO = NOTE_ALGO_IF_ELSE
define CH00_NOTE_LOOP = NOTE_LOOP_ACCUMULATOR
define CH00_NOTE_TESTING = NOTE_TESTING
define CH00_CHALLENGE_ID = CHALLENGE_ID_CH00
define CH00_LOOP_CHALLENGE_ID = CHALLENGE_ID_LOOP_SUM
define CH00_FIX_CHALLENGE_ID = CHALLENGE_ID_FIX_FUNCTIONS
define CH00_TRIO_CHALLENGE_IDS = (CH00_CHALLENGE_ID, CH00_LOOP_CHALLENGE_ID, CH00_FIX_CHALLENGE_ID)
define CH00_MENTOR_YARA = "yara"
define CH00_MENTOR_LIA = "lia"
define CH00_ROLE_PASSED = "pre_selecionado"
define CH00_TITLE = _("Nunca Venda Seu SSR!")
define CH01_FIRST_LABEL = "ch01_ep1"
define CH01_TEASER_TITLE = _("Capítulo 1: Café, Gambiarras e Seu Primeiro Script Python!")

## Nomes das batidas no log de playtest (só em desenvolvimento)
define CH00_BEAT_LOBBY = "1 Crachá, lobby e entrevista"
define CH00_BEAT_GUIDE = "2 Guia Mangá: algoritmos"
define CH00_BEAT_TRIO = "3 Trio de desafios (com os Guias Mangá 2 e 3)"
define CH00_BEAT_PROMOTION = "4 Reação, promoção e cena social"

define CH00_LOBBY_POSTER = "poster"
define CH00_LOBBY_METRICS = "metrics"
define CH00_LOBBY_COFFEE = "coffee"
define CH00_IMPRESSION_BOLD = "bold"
define CH00_IMPRESSION_FAN = "fan"
define CH00_IMPRESSION_COFFEE = "coffee"
define CH00_RULE_PROTECT_SSR = "protect_ssr"
define CH00_RULE_SELL_COMMON = "sell_common"
define CH00_RULE_POPUPS = "popups"
define CH00_LIA_REPLY_COVER = "cover"
define CH00_LIA_REPLY_CURIOUS = "curious"
define CH00_LIA_REPLY_KIND = "kind"
define CH00_FAREWELL_YARA = "yara"
define CH00_FAREWELL_LIA = "lia"
define CH00_FAREWELL_BOTH = "both"

label ch00_prologue:
    $ show_vn_hud = False
    $ current_chapter_label = DEFAULT_CHAPTER_LABEL
    $ dj_playtest.start_chapter(CH00_BEAT_LOBBY)

    $ dj_play_bgm(DJ_BGM_OFFICE)
    scene bg pixelneko_lobby with dissolve

    ## Abertura & Crachá de Visitante ------------------------------------------
    $ player_name = sanitize_player_name(renpy.call_screen("name_badge"))
    $ renpy.checkpoint()
    $ show_vn_hud = True

    ## BATIDA 1 — Chegada no Lobby + Escolha 1 (Quebra-gelo com protagonismo) --
    narrator "O visor do ar-condicionado marca dezesseis graus. A PixelNeko Studios refrigera servidores e, de brinde, candidatos."
    narrator "Cheiro de espresso forte. Na parede, um Dragão Estelar de três metros. Embaixo dele, eu, com uma pasta. Dentro da pasta, um currículo quase em branco."

    mc "Calma, [player_name]. Você finalmente pisou dentro do estúdio de Starlight Chronicles."
    mc "Eu não sei uma linha de código. Mas zerei o Abismo Estelar sem gastar um centavo. Isso é experiência profissional."
    narrator "{i}(Não é. Mas eu imprimi o print do ranking, caso alguém pergunte.){/i}"

    narrator "Faltam cinco minutos para chamarem o pessoal do Open House. Tempo suficiente pra eu fazer besteira em qualquer direção."

    ## ESCOLHA 1 — Quebra-gelo no Lobby (Dá voz ao MC + callback em cena) ------
    menu:
        "Ficar admirando o pôster gigante do Dragão Estelar":
            $ ch00_lobby_focus = CH00_LOBBY_POSTER
            mc "Olha isso... até o brilho das escamas bate com o banner do patch 1.4."
            mc "Se não me contratarem, só a asa esquerda já pagou a passagem de ônibus. A direita é lucro."

        "Espiar de perto o telão de métricas ao vivo na parede":
            $ ch00_lobby_focus = CH00_LOBBY_METRICS
            mc "Caramba, eles deixam o painel de jogadores online rodando bem aqui na recepção..."
            mc "Espera. Por que aquela linha vermelha tá descendo igual montanha-russa? E cadê a parte que sobe?"

        "Investigar a máquina de espresso cromada no canto":
            $ ch00_lobby_focus = CH00_LOBBY_COFFEE
            mc "Essa cafeteira tem mais botões que o painel da minha healer SSR. E deve bater mais forte."
            mc "Melhor não encostar. Ninguém respeita quem morre no tutorial."

    ## A Gafe no Telão + Entrada da Yara ---------------------------------------
    narrator "O telão de retenção mostra quantos jogadores voltam a cada dia. A linha vermelha despenca sem dó."
    narrator "O fórum tá reclamando desde ontem. Três das reclamações são minhas. Todas sobre um chapéu."

    mc "Ué, essa queda aí é moleza de arrumar! É só mandar dez giros grátis no correio de todo mundo!"

    $ dj_silence_bgm()
    narrator "Silêncio.{w=0.4} Até a máquina de espresso para de chiar."
    narrator "Eu tenho um ranking pessoal de silêncios. Em primeiro lugar, o da invocação que vem toda azul.{w=0.4} Vinha."

    $ introduce_mentor(CH00_MENTOR_YARA)
    show yara smug at center with dissolve
    $ play_voice_tag(CH00_MENTOR_YARA, "hmph")

    yara "...Maravilhoso."
    yara "E quando a economia de gemas evaporar, a fatura do servidor eu passo no seu cartão, fã nº 1?"

    mc "...Parcela?"

    narrator "Rabo de cavalo alto, fone pendurado no pescoço, jaqueta escura da startup. Um olhar que faria a impressora da recepção pedir desculpa."
    narrator "Ela puxa meu currículo da prancheta e lê tudo em dois segundos."

    mc "{i}(Sendo justo, sobrou um.){/i}"

    yara "Sem Python. Sem SQL. Sem estágio prévio."
    show yara neutral at center
    yara "Com um print de ranking.{w=0.4} Grampeado."
    mc "É referência profissional."
    show yara smug at center
    $ play_voice_tag(CH00_MENTOR_YARA, "tease")
    yara "Só pra eu não perder tempo: você veio pra seleção de Engenharia de Dados ou pro campeonato de cosplay?"

    if ch00_lobby_focus == CH00_LOBBY_POSTER:
        mc "Seleção! O Dragão Estelar do pôster tem três metros. A fantasia nem passava na catraca do ônibus."
    elif ch00_lobby_focus == CH00_LOBBY_COFFEE:
        mc "Seleção! E eu tô há cinco minutos do lado daquela cafeteira sem encostar. Isso é autocontrole!"
    else:
        mc "Seleção! Eu tava lendo o gráfico. Até abrir a boca, eu tava indo superbem!"

    mc "Eu jogo Starlight desde o beta fechado. Queria aprender a trabalhar com os dados do jogo."
    mc "Só que eu nunca programei, e—{w=0.4}{nw}"

    ## Entrada da Lia + Banter de Trio -----------------------------------------
    $ introduce_mentor(CH00_MENTOR_LIA)
    show yara neutral at left with move
    show lia excited at right, hop with dissolve
    $ dj_impact(vpunch)
    $ dj_play_bgm(DJ_BGM_OFFICE)
    $ play_voice_tag(CH00_MENTOR_LIA, "greet")

    lia "EI, Yara! Não assusta candidato antes do café! Depois pode, que eles já vêm tremendo!"
    lia "E esse conhece o nosso jogo! Ontem metade chamou o Dragão Estelar de 'lagarto amarelo'!"

    narrator "Mecha colorida, camisa xadrez aberta, notebook coberto de adesivos de gatinho. Ela não entrou no lobby. Ela deu spawn."

    mc "Lagarto?! É um dragão celestial de cinco estrelas! Lagarto nem tem dano em área!"

    show lia grin at right, hop
    lia "Esse já veio com a lore instalada! Prazer, [player_name] — sou a Lia, do time de Python!"
    lia "E a muralha de gelo ali é a Yara, nossa Tech Lead de Dados. O fone nem tá tocando nada, é só pra ninguém puxar assunto!"

    yara "Lia."
    lia "Viu? Ouviu tudo."

    show yara smug at left
    yara "Eu não contrato enciclopédia de lore. Eu contrato gente que não derruba produção sexta às cinco."

    mc "Prometer que não vou quebrar nada, eu não prometo."
    mc "Mas eu juntei gema por oito meses pra invocar um personagem de apoio. Desistir fácil não é comigo."

    show yara neutral at left
    narrator "A Yara abre a boca pra responder. Fecha."

    show lia grin at right
    lia "E aí, [player_name]: encara a chefe brava ou corre pra saída? Eu seguro o elevador, sem julgamento!"

    ## ESCOLHA 2 — Reação à Yara e Lia (Primeira Afinidade) --------------------
    menu:
        "Não sei programar ainda, mas aprendo rápido — me testa agora!":
            $ ch00_first_impression = CH00_IMPRESSION_BOLD
            $ add_affinity(CH00_MENTOR_YARA, 2)
            show yara blush at left
            $ play_voice_tag(CH00_MENTOR_YARA, "blush")
            yara "...Hmph.{w=0.3} Cara de pau você tem de sobra."
            narrator "Ela ajeita o fone no pescoço e encara o ar-condicionado como se ele tivesse falado."
            yara "Tá quente aqui."
            narrator "Dezesseis graus."
            show yara smug at left
            yara "Vamos ver se essa confiança sobrevive a cinco minutos na sala de dados."
            mc "Fechado. Só não vale começar pelo chefão final."
            yara "Já começou."

        "Valeu por me salvar, Lia! E o Dragão Estelar é claramente de elemento Luz.":
            $ ch00_first_impression = CH00_IMPRESSION_FAN
            $ add_affinity(CH00_MENTOR_LIA, 2)
            show lia excited at right, hop
            $ play_voice_tag(CH00_MENTOR_LIA, "tease")
            lia "Exato!! Finalmente alguém que lê as passivas nesse prédio!"
            mc "E a build dele só fecha se você não vender os artefatos SR sem querer!"
            lia "Eu vendi! Duas vezes! Na segunda foi de luto!"
            show yara smug at left
            $ play_voice_tag(CH00_MENTOR_YARA, "sigh")
            yara "Lia, quando terminar de adotar o candidato, devolve ele pra entrevista."
            yara "Sala de dados. Agora. Antes que eu mude de ideia."

        "Olha... posso começar passando café enquanto aprendo?":
            $ ch00_first_impression = CH00_IMPRESSION_COFFEE
            $ add_shared_affinity((CH00_MENTOR_YARA, CH00_MENTOR_LIA), 1)
            show yara shock at left
            $ play_voice_tag(CH00_MENTOR_YARA, "wait")
            yara "Aquela máquina custa mais que o seu celular e o seu aluguel juntos. Nem sonha."
            narrator "Primeiro sentimento visível da Yara hoje: medo. Pela cafeteira."
            if ch00_lobby_focus == CH00_LOBBY_COFFEE:
                mc "Eu sabia. Aquela cafeteira tinha cara de patrimônio tombado."
            else:
                mc "Anotado: ficar a três metros de distância da cafeteira."
            show lia grin at right
            lia "Relaxa, [player_name], eu passo! Ela só obedece a mim. A gente já brigou feio e já se perdoou!"
            show yara smug at left
            yara "Sala de dados. Agora. Antes que eu mude de ideia."

    ## Transição para a Sala de Dados + Incidente ------------------------------
    scene bg pixelneko_data_room with dissolve
    show yara neutral at left
    show lia panic at right, hop
    narrator "A sala de dados é um aquário de monitores azuis e post-its neon. Conto onze canecas vazias."

    $ dj_play_sfx(DJ_SFX_ALERT)
    $ dj_impact(hpunch)
    $ play_voice_tag(CH00_MENTOR_LIA, "shock")
    narrator "Dou dois passos e um alerta vermelho pisca no notebook da Lia. Juro que não encostei em nada."

    lia "YARA! O fórum de Starlight entrou em combustão!"
    lia "É o botão novo do patch, o 'Limpar Mochila Automática'! Tá todo mundo em pânico achando que ele vende SSR sem querer!"

    mc "Vender um SSR no automático?! E se for uma Astral Dragon Blade?!"
    mc "Eu conheço esse fórum. Já teve abaixo-assinado por causa de um chapéu."

    show yara explaining at left
    yara "Travei o botão hoje cedo. Ninguém perdeu nada. Ele só volta com o filtro certo."
    yara "A queda que você ia consertar com giro grátis? Metade daquilo é jogador com medo de clicar nesse botão."
    yara "Faltam sete semanas pro Mega Evento de Aniversário de 1 Ano. Se a economia de Starlight sangrar agora, a gente não chega lá."
    show lia neutral at right
    narrator "Ninguém faz piada. Até a Lia fica parada."
    narrator "A Yara desliza um notebook escuro pela mesa até ele encostar na ponta dos meus dedos."

    show yara smug at left
    yara "Você pediu uma chance, [player_name]. O código já tá escrito. Errado, mas escrito."
    yara "Antes de abrir o filtro, uma pergunta. Quero ver se você pensa como alguém de Dados."

    ## ESCOLHA 3 — Pergunta-Pegadinha da Yara (Aquecimento Pré-Desafio — 0 afinidade, GAP-D1)
    yara "Esse filtro vai processar milhares de mochilas em meio segundo. Se você só pudesse garantir uma coisa na regra número um, qual seria?"

    menu:
        "Proteger os itens SSR no topo — ninguém perdoa perder lendário!":
            $ ch00_first_rule = CH00_RULE_PROTECT_SSR
            show yara explaining at left
            $ play_voice_tag(CH00_MENTOR_YARA, "approve")
            yara "...Certo. O risco mais caro primeiro. Não foi um chute ruim."
            mc "Três anos de gacha. Minha mãe jurava que isso nunca ia servir pra nada."
            show lia grin at right
            lia "Liga pra ela! Agora! Eu confirmo tudo!"

        "Vender logo todo o lixo Comum ('C') pra esvaziar a mochila rápido!":
            $ ch00_first_rule = CH00_RULE_SELL_COMMON
            show lia excited at right, hop
            lia "Hahaha! Esse aí pensa igualzinho a mim às duas da manhã!"
            show yara smug at left
            yara "E é por alguém pensar assim que o rascunho atual quase triturou uma espada lendária."
            mc "Opa... então o perigo tá no que cai no 'resto' da regra?"

        "Colocar cinco telas perguntando 'Tem certeza mesmo?' antes de vender!":
            $ ch00_first_rule = CH00_RULE_POPUPS
            show lia grin at right, hop
            lia "Cinco pop-ups com sirene! E confete no último, pra premiar quem chegou lá!"
            show yara smug at left
            $ play_voice_tag(CH00_MENTOR_YARA, "sigh")
            yara "Ninguém chega lá. No terceiro, o jogador desinstala. Eu preciso de regra certa, não de prova de resistência."
            narrator "A Lia guarda um confete imaginário no bolso da camisa."

    show yara neutral at left
    mc "Tá, mas... eu nunca montei regra nenhuma. Minha carreira inteira foi apertar 'vender tudo'."

    show lia explaining at right, hop
    $ play_voice_tag(CH00_MENTOR_LIA, "explain")
    lia "Pera, pera — eu desenho! Quatro quadrinhos, e a Yara não suspira em nenhum!"

    ## BATIDA 2 — Explicação Estilo Guia Mangá (4 Painéis via Micro-Engine) ----
    $ dj_playtest.start_beat(CH00_BEAT_GUIDE)
    call dj_run_manga_panel(CH00_NOTE_ALGO) from after_algo_if_else

    show yara explaining at left
    show lia grin at right
    $ play_voice_tag(CH00_MENTOR_YARA, "explain")

    yara "Anotei no seu Caderno. Colar do caderno pode. Colar da Lia, não."
    lia "Ei!"
    ## Explica a DM do Cartão de Missão: sessão de visitante, só leitura (office-life-hub).
    yara "O pedido tá no NekoSlack. Conta de visitante."
    mc "Você tá do meu lado."
    yara "Se não tá escrito, ninguém pediu."
    mc "Bora salvar essa espada."

    ## BATIDA 3 — Trio de Desafios no Notebook do Estagiário (Micro-Engine) ---
    $ dj_playtest.start_beat(CH00_BEAT_TRIO)
    ## Desafio 1/3: filtro IF/ELSE (único que paga afinidade, GAP-D1).
    call dj_run_challenge(CH00_CHALLENGE_ID, CH00_MENTOR_YARA) from after_ch00_backpack_filter
    $ ch00_filter_failed_attempts = last_challenge_failed_attempts

    ## Ponte 1 → 2: Yara pensa em escala; a última fala antecipa o bug do acumulador.
    show yara explaining at left
    show lia neutral at right
    ## Retorno da Escolha 3 (primeira regra).
    if ch00_first_rule == CH00_RULE_PROTECT_SSR:
        mc "SSR no topo. Eu falei isso antes de abrir o notebook. Alguém anotou?"
    elif ch00_first_rule == CH00_RULE_SELL_COMMON:
        mc "O perigo tava mesmo no 'resto'. O else ia levar a espada junto."
    elif ch00_first_rule == CH00_RULE_POPUPS:
        lia "E sem nenhum pop-up! ...Nem umzinho, com confete?"
    yara "Trancou a espada. Ótimo. Agora o financeiro vai perguntar quanto ouro esse botão despeja na economia."
    mc "Dez mais vinte e cinco, trinta e cinco. Pronto, próxima!"
    show yara smug at left
    $ play_voice_tag(CH00_MENTOR_YARA, "hmph")
    yara "...Isso numa mochila. A gente tem duzentas mil."
    narrator "Olho pros meus dedos. São dez."
    show lia grin at right, hop
    lia "Na mão ninguém soma! Nem com café triplo, e café triplo já é energia emprestada do você de amanhã!"
    show lia explaining at right
    $ play_voice_tag(CH00_MENTOR_LIA, "explain")
    lia "Você escreve a conta uma vez e o for repete pra cada item. Tipo auto-battle!"
    yara "Desde que o seu auto-battle não zere o placar a cada round."

    ## Guia Mangá 2: laço for + acumulador (antes do desafio 2).
    call dj_run_manga_panel(CH00_NOTE_LOOP) from after_loop_accumulator

    ## Desafio 2/3: laço for com acumulador.
    call dj_run_challenge(CH00_LOOP_CHALLENGE_ID, CH00_MENTOR_LIA) from after_ch00_loop_sum

    ## Ponte 2 → 3: a Lia tem medo de ter o código julgado (semente do arco dela).
    show lia panic at right, hop
    $ play_voice_tag(CH00_MENTOR_LIA, "shock")
    lia "Ai. Ai, ai. Essa função aí... eu tenho uma igualzinha no relatório do evento."
    show yara smug at left
    yara "Igualzinha, ou uma que funciona?"
    show lia grin at right
    lia "Escrevi de madrugada! Funcionava na minha máquina! ...A gente tava com muito sono, eu e a máquina."
    mc "Não é isso que os devs falam logo antes do servidor cair?"
    show yara explaining at left
    yara "O relatório sai hoje. Antes de mexer, lê como a gente testa aqui — e conserta só o que quebrou."
    show lia neutral at right
    narrator "A Lia puxa o notebook dois centímetros pra longe de mim. Depois empurra de volta."
    $ play_voice_tag(CH00_MENTOR_LIA, "blush")
    lia "{cps=32}E se o bug for muito vergonhoso... fica entre a gente, tá?{/cps}"

    ## ESCOLHA DA LIA — responder ao pedido dela (0 afinidade, para manter o equilíbrio Yara/Lia)
    menu:
        "Que bug? Não vi bug nenhum.":
            $ ch00_lia_reply = CH00_LIA_REPLY_COVER
            show lia grin at right, hop
            lia "Você nem abriu o arquivo ainda!"
            mc "Por isso mesmo. Tô treinando."

        "Só se você me contar a história dele.":
            $ ch00_lia_reply = CH00_LIA_REPLY_CURIOUS
            show lia panic at right, hop
            lia "Tem pizza fria, prazo e um Ctrl+V. Não pergunta do Ctrl+V."
            mc "Agora eu só quero saber do Ctrl+V."

        "Relaxa. Todo mundo tem um código desses.":
            $ ch00_lia_reply = CH00_LIA_REPLY_KIND
            lia "...Você nunca escreveu um código."
            mc "Então imagina o meu."
            show lia grin at right
            lia "Tá. Esse eu quero ver."

    ## Guia Mangá 3: testes e depuração (antes do desafio 3).
    call dj_run_manga_panel(CH00_NOTE_TESTING) from after_testing_debugging

    ## Desafio 3/3: consertar as funções do relatório da Lia.
    call dj_run_challenge(CH00_FIX_CHALLENGE_ID, CH00_MENTOR_YARA) from after_ch00_fix_functions
    $ ch00_rank = combine_chapter_mastery(CH00_TRIO_CHALLENGE_IDS)

    ## BATIDA 4 — Reação Dinâmica (Zero Exploit!) + Promoção -------------------
    $ dj_playtest.start_beat(CH00_BEAT_PROMOTION)
    show yara neutral at left
    show lia excited at right, hop
    $ play_voice_tag(CH00_MENTOR_LIA, "approve")

    lia "Filtro, soma e relatório: TUDO VERDE! A Astral Dragon Blade tá trancada e o fórum já pode apagar as tochas!"
    if ch00_filter_failed_attempts > 0:
        mc "Quando aquele terminal ficou vermelho, eu comecei a escrever meu pedido de desculpas pro fórum. Em tópicos."
    else:
        mc "Faz dezesseis graus nesse prédio e eu tô suando igual em fim de pity!"
    ## Retorno da escolha da Lia; o `else` também atende saves feitos antes de ela existir.
    if ch00_lia_reply == CH00_LIA_REPLY_CURIOUS:
        mc "Consertei o relatório, Lia. Agora você me deve a história do Ctrl+V."
        lia "Que Ctrl+V?"
    elif ch00_lia_reply == CH00_LIA_REPLY_KIND:
        lia "E você nem riu do meu código."
        mc "Tô guardando pro meu."
    else:
        mc "E bug vergonhoso no relatório? Que bug? Não vi nada."

    if ch00_rank in (RANK_S, RANK_A):
        narrator "A Yara confere o terminal verde duas vezes. Na terceira, confere se o cabo do monitor tá bem encaixado."
        show yara blush at left
        $ play_voice_tag(CH00_MENTOR_YARA, "blush")
        yara "...Espera.{w=0.3} Você fechou todos os casos sem precisar da cola final?"
        narrator "Dois segundos de silêncio. Ela aumenta o brilho do monitor, que já estava no máximo."
        if ch00_rank == RANK_S:
            yara "{cps=24}Três desafios, zero dicas. ...Toma o selo SSR. Não se acostuma.{/cps}"
        else:
            yara "{cps=24}Não foi perfeito. Mas foi você que fechou. ...Aceitável.{/cps}"
        show yara smug at left
        yara "Viu? Nenhum giro grátis."
        mc "Tá bom, Tech Lead. Retiro os dez giros."
    else:
        show yara happy at left
        $ play_voice_tag(CH00_MENTOR_YARA, "approve")
        yara "Quebrou, pediu ajuda, consertou."
        yara "Metade dos candidatos para no 'quebrou'."
        show yara smug at left
        yara "E viu? Nenhum giro grátis."
        mc "Valeu, Yara! Da próxima eu fecho sem dica nenhuma. Prometer, eu não prometo."

    narrator "A Yara me estende um crachá de plástico com o logo do gato pixelado. O gato sorri. Ela, quase."

    $ set_player_role(CH00_ROLE_PASSED)
    show yara happy at left
    yara "Crachá provisório. Não perde, que o RH cobra."
    ## Retorno da Escolha 2 (primeira impressão).
    if ch00_first_impression == CH00_IMPRESSION_BOLD:
        yara "Você pediu pra ser testado. Testei."
    elif ch00_first_impression == CH00_IMPRESSION_FAN:
        lia "Escrevo 'elemento Luz' embaixo do nome? Cabe!"
        yara "Não cabe."
    elif ch00_first_impression == CH00_IMPRESSION_COFFEE:
        yara "E a vaga é de Dados. A cafeteira continua proibida."
    show yara neutral at left
    narrator "Ela devolve meu currículo. No canto, só os dois furinhos do grampo."
    mc "Tá faltando o print."
    yara "Não tá."
    show yara smug at left
    yara "Hoje você escolheu linha pronta. Amanhã, nove em ponto, você digita."

    mc "Digitar? Do zero?! A coisa mais longa que eu já digitei foi reclamação no fórum!"

    show lia grin at right, hop
    lia "{cps=58}Psiu! Amanhã eu chego quinze minutos antes com café duplo e te ensino Python antes da chefe! Se ela perguntar das gambiarras, a gente nunca se viu e o café veio sozinho!{/cps}"

    yara "Eu tô a dois metros de você, Lia."

    ## ESCOLHA 4 — Cena Social de Encerramento (Harém / Slice-of-Life + Replay)
    narrator "O Open House acabou. Aperto o botão do elevador e torço pra ele demorar."

    menu:
        "Ficar dois minutos conversando com a Yara perto da saída":
            $ ch00_farewell = CH00_FAREWELL_YARA
            $ add_affinity(CH00_MENTOR_YARA, 2)
            hide lia with dissolve
            show yara neutral at center with move
            mc "Ei, Yara... posso perguntar uma coisa sincera antes de ir?"
            yara "Se for sobre taxas de banner, a resposta é não."
            mc "Não é! Eu achei que você ia me mandar embora em dez segundos. Por que decidiu me testar?"
            narrator "Ela para com a mão na maçaneta. O sarcasmo sai do rosto dela sem avisar."
            show yara blush at center
            $ play_voice_tag(CH00_MENTOR_YARA, "blush")
            yara "...Você disse que não prometia não quebrar nada."
            narrator "Espero a piada. Ela não vem."
            yara "Quem promete é quem me dá medo."
            narrator "Procuro esse silêncio no meu ranking.{w=0.4} Não acho."
            show yara smug at center
            yara "Não se atrasa amanhã às nove. Eu odeio atraso."
            mc "Pode deixar. Nove em ponto — com caderno na mão!"
            show yara blush at center
            yara "E o ar-condicionado tá com defeito. Esquentou. Vou abrir um chamado."
            narrator "Olho o visor. Dezesseis graus."

        "Tomar um café rápido com a Lia antes de ir embora":
            $ ch00_farewell = CH00_FAREWELL_LIA
            $ add_affinity(CH00_MENTOR_LIA, 2)
            hide yara with dissolve
            show lia excited at center with move
            $ play_voice_tag(CH00_MENTOR_LIA, "approve")
            lia "Isso!! Bora pra copa antes que o pessoal de Arte seque a garrafa! Eles nem bebem, eles molham o pincel!"
            mc "Lia, fala a verdade: a Yara é sempre exigente assim ou eu peguei ela num dia difícil?"
            show lia grin at center
            lia "Hoje foi o dia fofo! Semana passada ela segurou um pico de jogadores sozinha até meia-noite. Nem pizza pediu!"
            lia "Eu? Eu sou a da fita isolante. Ela é a da arquitetura."
            show lia neutral at center
            narrator "Ela toma mais um gole. O copo já tava vazio."
            lia "...Funciona, tá? Quase sempre."
            mc "Comigo funcionou. Se você não tivesse aparecido, eu ainda tava congelado na frente daquele telão. Obrigado, Lia."
            narrator "Pela primeira vez hoje, a Lia não tem uma frase pronta. Dura um segundo e meio."
            show lia excited at center, hop
            lia "Tamo junto, parceiro! Amanhã seu primeiro 'print' vai brilhar mais que um SSR!"

        "Ficar zoando com as duas antes de pegar o elevador":
            $ ch00_farewell = CH00_FAREWELL_BOTH
            $ add_shared_affinity((CH00_MENTOR_YARA, CH00_MENTOR_LIA), 1)
            mc "Sendo bem honesto: eu entrei perdendo uma discussão pra um gráfico e tô saindo com crachá."
            show lia grin at right, hop
            lia "E com trauma vitalício de vender a Astral Dragon Blade! É o nosso kit de boas-vindas!"
            show yara smug at left
            yara "Se o trauma impedir vocês dois de subir código sem filtro em produção, eu chamo de treinamento."
            if ch00_lobby_focus == CH00_LOBBY_COFFEE:
                mc "Amanhã eu chego pronto pra aprender Python. E a três metros da cafeteira milionária."
            elif ch00_lobby_focus == CH00_LOBBY_METRICS:
                mc "Amanhã eu chego pronto pra aprender Python. E sem consertar gráfico na base do palpite."
            else:
                mc "Amanhã eu chego pronto pra aprender Python. E só tiro foto do pôster depois do expediente."
            show yara happy at left
            yara "Até amanhã às nove, [player_name]."
            show lia excited at right
            lia "Tchauuu! Dorme bem, que hoje foi só o tutorial do caos!"

    ## Encerramento narrativo + Tela de Finalização da Demo (modal, zorder 105) -
    ## Gancho do Cap. 1: a Yara só explicou metade da queda (Batida do incidente); a outra metade fica no ar.
    scene bg pixelneko_lobby with dissolve
    narrator "Amanhã às nove. Café, gambiarras e o meu primeiro script em Python."
    narrator "No lobby, o telão continua ligado. A linha vermelha parou de cair, mas não subiu."
    mc "{i}(A Yara falou que metade da queda era medo do botão.{w=0.4} E a outra metade?){/i}"

    $ show_vn_hud = False
    $ complete_prologue()
    $ dj_playtest.finish_chapter()
    $ renpy.checkpoint()
    ## A tela só devolve o controle por "Continuar", que existe quando o jogo já tem o Cap. 1.
    call screen chapter_end_card(CH00_TITLE, CH00_TRIO_CHALLENGE_IDS, CH01_TEASER_TITLE, CH01_FIRST_LABEL)
    ## Voltar daqui deixaria refazer o fim do Cap. 0 com o Cap. 1 em andamento.
    $ renpy.block_rollback()
    jump expression CH01_FIRST_LABEL
