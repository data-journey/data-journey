# Final da Íris · Provisório (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue `endings.md`, seção 5. Entra depois do segundo café (`ending-common.md`, Parte 2) e termina no último quadro (Parte 3).
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **PERGUNTAR** é uma roda de perguntas. **RESPONDER** é uma escolha única.
**Pontos:** nada aqui paga pontos.
**Quando:** sexta, 22h.
**Crachá:** a etiqueta "provisório" é a do 3.2. A Íris recolou a ponta no 3.8 e no 7.7.
**Tom:** baixo e devagar. Da unha na etiqueta até a lixeira não há conversa, só gesto. Sem declaração, sem beijo.

---

## Cena 1 · A de baixo

**Cenário:** `pixelneko_archive_night`

*A festa chega pelo piso, só o grave.*

- narrator "Às nove e cinquenta a festa assinou um guardanapo. Vinte e seis assinaturas e uma mancha de patê. Às nove e cinquenta e um, a Íris sumiu com ele."
- narrator "Subo um andar. Tem uma luz verde no fim do corredor."
- *se o Bond Event Íris 5 já passou:* narrator "A porta está aberta, com a caixinha de papelão segurando embaixo. 'Abrir depois.' Não bate mais."
- narrator "Ela está de pé na frente das gavetas, com o guardanapo esticado num plástico. Parece que está pondo um bebê pra dormir."
- narrator "Trago a caneca com as duas mãos. É a minha, a que ela etiquetou. Não achei outra à altura."
- *imagem:* `labelled_mug`

*Se `ch07_eve` for `CH07_EVE_IRIS`:*

- narrator "Ela já está segurando outro guardanapo, limpo, dobrado em quatro, do tamanho exato de um fundo de caneca."
- iris (neutral) "Calculei que viria quente."
- mc "Você calculou que eu vinha?"
- iris (blush) "Calculei que viria quente."

*Nos outros casos:*

- iris (neutral) "É para mim?"
- mc "É."
- narrator "Ela procura o remetente na caneca. 'De: [player_name].' Lê, como se não tivesse sido ela quem escreveu."
- narrator "Eu tinha uma frase pronta sobre a cafeteira. O 'é' passou na frente."

*Em todos os casos:*

- iris (happy) "Obrigada. Vinte e duas horas e três minutos."
- narrator "Ela abre uma gaveta. 'Festas.' Deita o guardanapo lá dentro. Fecha."
- narrator "Aí eu vejo a de baixo."
- narrator "É igual a todas. A mesma madeira, o mesmo puxador. Só não tem etiqueta."
- narrator "Aqui até o teto tem etiqueta. Aqui a etiquetadora tem etiqueta."
- narrator "Não encosto."
- mc "Posso?"
- narrator "Ela pensa. Leva o tempo que uma pessoa leva pra mudar de cidade."
- iris (neutral) "...Pode. Com as duas mãos, por favor."

## Cena 2 · A gaveta

- narrator "Abro. Não range. Alguém passa óleo nisso."
- narrator "É uma régua. É uma folha dobrada. É um papel de bolacha, liso como cédula. Cada coisa num saquinho, cada saquinho com uma data."
- narrator "Demoro. Não é devagar que eu leio. É que eu conheço essa régua."
- mc "Essa ficou no meu monitor. Na semana do evento."
- iris (neutral) "De quinta a sexta. Eu a aposentei."
- narrator "A folha dobrada é o `nunca_mais.sql`. Impresso."
- narrator "Tem também um rascunho da ata, da Semana 4. A reunião."

*Conforme `ch04_truth`:*

- *`CH04_TRUTH_TELL`:* narrator "Só tem uma linha passada a limpo. 'Sabíamos. Desde quarta.' Do lado, o meu nome. Ela sublinhou com a régua."
- *`CH04_TRUTH_YARA`:* narrator "Tem uma linha em branco, de três centímetros. Embaixo, 'Sabíamos', e o nome da Yara. Do lado do espaço vazio, a lápis, o meu."

*Em todos os casos:*

- mc "Íris. Essa gaveta é sobre mim."
- iris (blush) "Primeiro: sim."
- narrator "Não tem segundo. Ela bebe um gole de café e olha por cima da caneca."

*Se o Bond Event Íris 3 já passou:*

- narrator "Num cantinho, sozinha, uma etiqueta que não é dela. É o meu nome inteiro, com a minha letra."
- iris (neutral) "Eu disse que contaria onde ela vai. É nesta gaveta. Na frente."
- mc "E por que não colou?"
- iris (sad) "Eu ainda não sabia se era o lugar certo. Cola é muito definitivo."

### PERGUNTAR · Íris, diante da gaveta aberta (saída: "Olhar a ficha da frente")

- **"Por que você guardou uma embalagem de bolacha?"**
  - iris (neutral) "A bolacha acabou. A data, não."
  - mc "Que data?"
  - iris (blush) "A da véspera. Eu abri no escuro, e ninguém foi para casa. Está no verso."
- **"Tem alguma coisa minha que você não guardou?"**
  - narrator "Ela procura na memória. Dá pra ver as gavetas abrindo atrás dos óculos."
  - iris (neutral) "Um espirro. Semana 4."
  - mc "Inventário cheio?"
  - iris (sad) "Eu não tinha saquinho."
- **"E o que aqui é seu?"**
  - iris (neutral) "Nada. É uma gaveta sobre você."
  - mc "A letra é toda sua."
  - narrator "Ela relê uma etiqueta como se tivesse acabado de conhecer quem escreveu."
  - iris (happy) "Esta tem os dois nomes. E a hora." *(só se `ch07_eve` = `CH07_EVE_IRIS`; é a folha da véspera)*

- narrator "Na frente de tudo tem uma ficha de cartolina. O meu nome. Data de chegada. Cargo, riscado três vezes e atualizado três vezes."
- narrator "O último campo não tem nada."
- tela `Permanência: ______________`
- iris (neutral) "É um campo obrigatório."
- narrator "Ela põe a caneca no porta-copo. Acerta o ângulo da asa."
- iris (sad) "Está em branco há cinco semanas. Eu não gosto disso."

*Conforme `ch06_signature`; a folha do incidente não está na gaveta, só o guardanapo da festa, que ela abre de novo:*

- narrator "Ela vai até a gaveta de cima. Volta com o guardanapo. Acha o meu nome no meio dos vinte e seis sem precisar procurar."
- *`CH06_SIGN_FIRST`:* iris (neutral) "Em cima de todos. Você tem esse hábito. Assina antes de saber se dói."
- *`CH06_SIGN_LAST`:* iris (neutral) "Embaixo de todos. Você tem esse hábito. Espera ver se coube todo mundo."
- *`CH06_SIGN_BESIDE`:* iris (neutral) "Junto da Yara, outra vez. A dela estava torta. A sua, não."
- iris (sad) "Eu sei onde você assina. Não sei por quanto tempo."

## Cena 3 · O barulhinho

*A festa some do fundo.*

- narrator "Podia dizer alguma coisa. Tenho umas quatro frases. Todas dariam uma etiqueta bonita."
- narrator "Tiro o cordão do pescoço. Ponho o crachá na mesa, entre nós dois, com o gato virado pra ela."
- *imagem:* `badge_junior`
- narrator "'Provisório.' As pontas estão gastas. Ela já colou isso de volta duas vezes, com o polegar, contando até dez."
- narrator "'O que está etiquetado não se perde.' Foi o que ela disse na primeira."
- narrator "A Íris olha o crachá. Olha pra mim. Eu não faço que sim. Só não tiro a mão da mesa."
- narrator "Ela segura uma ponta com a unha."
- narrator "No dia do evento, com trinta e oito mil contas na tela, essa mão não tremeu. Está tremendo."
- narrator "Puxa."
- narrator "A etiqueta sai inteira. Faz um barulhinho comprido, de coisa que estava ali havia muito tempo."
- narrator "No plástico fica um retângulo mais claro. Embaixo dele, 'Júnior', sozinho."
- narrator "Ela olha o papel grudado no dedo. O outro braço já está indo buscar uma pastinha. Vai sem ela."
- narrator "Para no meio."
- narrator "Os dedos se fecham. Devagar, um depois do outro, como quem aprende. O papel estala."
- narrator "Ela abre a mão em cima da lixeira."

**Ilustração:** `end_cg3`

*Uma pausa.*

- narrator "Nós dois olhamos pra dentro da lixeira. É o mínimo de respeito."
- iris (shock) "Primeiro: eu nunca joguei nada fora por vontade própria."
- iris (neutral) "Segundo: como se faz?"
- mc "Acho que já foi."
- iris (panic) "É só isso? Não há um protocolo?"
- mc "Quer que eu pegue de volta? Ainda dá."
- narrator "Ela se inclina. Olha a bolinha de papel. A mão vai até o bolso do cardigã e não tira a caneta."
- iris (neutral) "Não é necessário. Guardar é para o que pode ir embora."
- mc "{i}(Ela ouviu o que disse. Eu também. A lixeira ficou muito interessante.){/i}"
- narrator "O grave da festa volta a bater no piso. Uma música. Meia música."
- iris (neutral) "Terceiro."
- narrator "Ela nunca tinha chegado ao terceiro sem saber qual era."
- narrator "Procura na prateleira. Procura na caneca. Não está em nenhuma das gavetas."
- iris (blush) "...Terceiro: você quer subir? Eu não tenho mais nada para arquivar hoje."

### RESPONDER

1. **"Quero."**
   - iris (happy) "Primeiro: ótimo."
   - narrator "Ela procura o segundo. Procura de verdade. Desiste e pega a caneca."
2. **"Só se a prancheta ficar."**
   - narrator "Ela olha pra prancheta. Puxa a cadeira das visitas e põe a prancheta nela, sentada."
   - iris (blush) "Ela entende. Hoje ela é visita."
3. **"Oferecer o braço."** *(ação, não vira mensagem)*
   - narrator "Ela mede a distância com os olhos. Chega mais perto do que mediu."
   - iris (blush) "São sete passos até a luz. Posso ter contado errado. Ande devagar."
- narrator "Na porta, ela para. Volta sozinha. Abre a tampa da caneta boa, a de tinta."
- narrator "Escreve na ficha. No último campo. Uma palavra só, sem rascunho."
- narrator "Não vejo qual. Ela não esconde. Sou eu que olho pro outro lado. Quero ter alguma coisa pra perguntar na segunda."
- narrator "Ela sopra a tinta. Apaga a luminária."
- narrator "No escuro, procuro o barulho da gaveta fechando."
- narrator "Não vem."

*→ `ending-common.md`, Parte 3.*
