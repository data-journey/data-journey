# Finais · Dalva, a última sexta (diálogo completo)

**Situação:** versão 1, para o criador ajustar. Segue a linha "Finais" do arco em [../dalva.md](../dalva.md).
**Leitura:** cada linha é uma caixa de texto. `(rosto)` é a expressão. **RESPONDER** é uma escolha única. `tela` é o celular da Dalva ou a caderneta.
**Ordem:** antes da Parte 1 de `ending-common.md`. Igual nos 5 finais.
**Pontos:** nada aqui paga pontos.
**Quando:** sexta, uma semana depois do evento, 8h10. Ele ainda não sabe da efetivação.
**Variáveis:** lê `dalva_visits` e `dalva_tab_open`. Se a caderneta ainda não tem o nome dele, `dalva_tab_open` vira `True` aqui.
**Limite:** o Murilo não aparece. O preço do pão não é dito: o 11 é só a dívida.

---

## Cena · Um do lado do outro

**Cenário:** `corner_bakery`

- narrator "Oito e dez. Faz uma semana que nada quebra. Entro na padaria da esquina sem olhar o celular, só pra ver como é."

*Se `dalva_visits` = 0:*

- narrator "É a primeira vez que eu entro aqui sozinho e sem pressa. Atrás do balcão, uma senhora de batom vermelho me olha como quem confere troco."
- dalva (neutral) "Até que enfim entrou. Eu sou a Dalva. O forno é do padeiro, o resto é meu. Senta."

*Se `dalva_visits` ≥ 1:*

- dalva (neutral) "Dormiu? Dormiu. Tá até com cara de gente."
- narrator "A Dalva manda neste balcão. O meu pingado já está servido."

*Em todos os casos:*

- narrator "Vou sentar. O banco da ponta está sem almofada. Ela está pendurada na porta, no sol, pingando."
- dalva (stern) "Nesse não. Lavei a almofada. É do meu neto, o Murilo. Mudou de cidade pra estudar. Chega amanhã."
- narrator "Mudo de banco. Ela passa o pano no que eu não usei."
- dalva (neutral) "Você é do joguinho. Então me explica uma coisa."
- narrator "Ela põe o celular em cima do balcão, com a tela pra cima. Parece que trouxe a prova do crime."
- dalva (stern) "Quase sete meses eu entro, mando um pãozinho pro Murilo e saio. Nunca joguei. Aí teve a festa, e ele me chamou."
- mc "Na sexta? À meia-noite?"
- dalva (grin) "De batom."
- dalva (neutral) "O bonequinho dele do lado do meu. Apareceu um bicho. Fui dar bom-dia."
- mc "...A senhora foi dar bom-dia pro monstro?"
- dalva (stern) "Ele chegou, a gente cumprimenta. Quarenta segundos. Caí dura."
- tela `Your first battle: 0m 40s`
- dalva (stern) "Defeito."
- narrator "Olho a tela. Olho pra ela. Não tem defeito nenhum ali, e nós dois sabemos."

### RESPONDER · Quarenta segundos

1. **"Na minha primeira, eu durei vinte."**
   - dalva (grin) "Vinte? E te deram emprego?"
   - narrator "Ela me serve mais café. Foi a única pessoa que já me serviu por uma derrota."
2. **"E o Murilo, fez o quê?"**
   - dalva (quiet) "Ficou parado do meu lado. Podia ter corrido. Caiu também."
   - narrator "Ela limpa o açucareiro. O açucareiro já estava limpo."
3. **"Devolver o celular com as duas mãos."** *(ação, não vira mensagem)*
   - narrator "Ela pega com as duas também. Não apaga a tela."
   - dalva (quiet) "Ele escreveu 'de novo?'. Com interrogação. Eu disse que ia pensar."

- narrator "Na minha primeira semana eu escrevi uma regra. Pra contar como jogador, tem que ter entrado há pouco tempo e ter jogado uma partida. As duas coisas."
- narrator "Entrou. Jogou. Não precisei abrir tabela nenhuma."
- mc "Dalva. Agora a senhora conta."
- dalva (neutral) "Conto o quê?"
- mc "Conta. Como jogadora."
- narrator "Ela ajeita o lápis na orelha. Ajeita de novo. O lápis não tinha saído do lugar."
- dalva (stern) "Quarenta segundos, e já querem me contar. Come."

*Som: o celular dela vibra no balcão.*

- tela `Murilo: vó chego amanhã às 10. tem sonho?`
- dalva (quiet) "Eu não perguntei nada."
- narrator "Ela lê outra vez. Vai até a porta e vira a almofada, pra secar do outro lado."
- narrator "Ponho o dinheiro no balcão."

*Se `dalva_tab_open` for `True`:*

- narrator "Ela abre a caderneta na página com o meu nome e vai riscando. Café, pão, café. Para na última linha."
- dalva (stern) "Faltou onze."
- mc "Eu sei."

*Se `dalva_tab_open` for `False` (vira `True`):*

- narrator "Ela conta, separa umas moedas e empurra de volta. Tira uma caderneta do prego. Copia o nome do meu crachá numa página limpa, letra por letra."
- tela `[player_name] · 11`
- mc "Mas eu tenho o dinheiro."
- dalva (neutral) "Eu sei. Quem deve, volta."

*Em todos os casos:*

- narrator "Ela olha o número. Olha o banco vazio, sem almofada."
- dalva (grin) "Onze! Um do lado do outro!"
- narrator "No fim do balcão, um senhor aplaude."
- dalva (stern) "Vai trabalhar. Segunda, a almofada já tá livre."

*→ `ending-common.md`, Parte 1.*
