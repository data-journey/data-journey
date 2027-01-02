# Dalva · A dona do balcão

**Situação:** versão 1, aprovada pelo criador em 2026-12-28, com o arco até os finais. Cenas do Cap. 1: [dialogue/ch01-cafe.md](dialogue/ch01-cafe.md). Regras do mapa: `office-life-hub/spec.md`.

## 1. Ficha
- **Quem é:** uns 60 anos ("cinquenta e nove", há alguns anos). Manda no balcão da padaria da esquina, das 6h30 às 10h, de segunda a sexta. O padeiro manda no forno. Os dois discordam sobre onde termina o forno.
- **Quer:** que o neto responda sem ela precisar pedir.
- **Fachada:** joga "pelas gemas" e acha que gacha é bingo sem cantor.
- **Verdade:** entra às seis, pega as gemas, manda um pãozinho para o Murilo e sai. Nunca jogou uma partida. Quando ele não responde, ela diz que o jogo está com defeito.
- **Medo:** virar obrigação na vida dele. Por isso reclama do jogo e nunca dele.
- **Defeitos:** decide pelos outros, não pede desculpa, castiga com o tamanho do copo. Quer notícia do neto por qualquer caminho, menos perguntar a ele.
- **Vaidade:** a voz. Cantou bingo no salão da igreja por vinte anos e nunca repete uma rima.
- **O que ela dá ao protagonista:** uma dívida. "Quem deve, volta." Ele tem medo de ser turista, e ela abre uma página com o nome dele na caderneta do fiado. Não explica o gesto.
- **O que ele dá a ela:** alguém que lê a tela sem mentir e que se recusa a espiar.

**Murilo, o neto:** 18 anos. Mudou de cidade há cinco meses, para estudar. Instalou o jogo no celular dela na véspera da mudança e fez o tutorial por ela. Só aparece por mensagem ou pelo que ela conta. Não tem voz nem retrato.

## 2. Voice Card
- **Ritmo:** pergunta e responde sozinha: "Dormiu? Não dormiu." Frases curtas, quase sempre uma ordem. No máximo 2 dessas por cena, fora o bloco de apresentação.
- **Humor:** absurdo dito como regra da casa. Nunca acha que está sendo engraçada, a não ser quando canta número.
- **Quando está mexida:** limpa um lugar que já está limpo, baixa a voz e volta com uma ordem.
- **Metáforas:** pão, troco, fiado, fila, bingo.
- **Chama ele de:** "moço". O nome só aparece na caderneta.
- **Chama o jogo de:** "o joguinho". O Dragão Estelar dela se chama Valdir.
- **Nunca diz:** "saudade", "meu filho" e "menina" (são da Dona Nanci), termo técnico, conselho de vida em forma de ditado bonito.
- **Teste do Crachá Coberto:** Yara mede e ironiza; Lia exagera e se atropela; Dalva manda e cobra. A Dona Nanci fofoca da vida dos outros; a Dalva não conta nada de ninguém.

**Retrato:** 1 só, com 4 expressões: `neutral` (confere), `grin` (canta número ou venceu a discussão), `stern` (sobrancelha, mão na cintura), `quiet` (olha para o celular, não para ele). Batom vermelho, lápis na orelha, pano no ombro, avental. Sem clipe de voz no Cap. 1.

## 3. Regras
**O que ela não sabe:** nada da investigação, dos bots, dos números ou das pessoas do time. Percebe quando ele esconde algo e pergunta só com a sobrancelha.

**O que ele não faz:**
- Não conta segredo da empresa. Pode falar do que aprendeu e do que já é público.
- Não abre a conta dela nem a do Murilo. É a lição do 1.5. Tudo o que descobre está no celular dela, à vista dos dois.
- Não corrige a vida dela. Quando dá conselho, ela cobra que ele siga o mesmo.

**A conta dela nos dados (para não contradizer o roteiro):**
- O presente é um **pãozinho de energia**, não gemas. Fica fora das consultas de presente de gemas do Cap. 3.
- Zero partidas desde sempre. Pela regra do 1.4, não é jogadora ativa, e a regra está certa para a pergunta do trabalho. Ela está fora dos 40 mil.
- Entra todo dia e faz 1 giro aos sábados. Não nasceu em lote. No Cap. 4, está entre os 148 mil: são contas de gente, não só de quem joga.
- Não está no servidor 7 nem em nenhuma lista de bloqueio.

**Jogo:** amizade, sem romance, sem pontos e sem Bond Event. Nada importante para a história principal fica só aqui. Quem pula um capítulo inteiro de café precisa entender a próxima visita: toda cena diz em uma frase quem é o Murilo.

**Escala:** ela sai às 10h. Por isso não aparece nas cenas da padaria em 1.7 (fim da manhã) e 5.5 (fim da tarde). No Bond Lia 2 (6h10), ainda não chegou.

## 4. Piadas e objetos que mudam
| Fio | Cap. 1 | Depois |
| :-- | :-- | :-- |
| A conta é sempre 11 | uma rima nova por dia; na quinta, brava, ela não canta; na sexta, ele tenta cantar e é proibido | o preço muda uma única vez, no Cap. 6, e ela precisa de rima nova às pressas |
| O senhor do fim do balcão | aplaude, espera a rima e guarda as mãos | no Cap. 7, canta uma pedra; é a primeira fala dele |
| A caderneta | o nome dele entra na segunda visita ou depois (na sexta, no Cap. 1) | nos finais, ele paga tudo, menos 11 |
| "Tá com defeito" | o jogo | cada vez menos o jogo; no fim, ela usa para a própria derrota |

Se o nome não entrou na caderneta no Cap. 1 (`dalva_tab_open` = `False`), entra na próxima visita em que `dalva_visits` ≥ 1.

## 5. Escolha lembrada
`ch01_dalva_rule` (quarta do Cap. 1): ela pergunta se está na lista de quem joga.
Em qualquer valor preenchido, o gancho do 1.9 ganha 1 caixa: "(Uma eu sei. Ela manda pão.)".

| Valor | O que ele fez | Quinta do Cap. 1 | Cap. 4 |
| :-- | :-- | :-- | :-- |
| `said_yes` | mentiu | "Já subi de posição?" | ele desfaz a mentira. Ela já sabia: "Você mastigou esquisito." |
| `said_no` | disse a verdade | "Hoje eu entreguei de novo." | "Agora eu entrei? Demorou." |
| `dodged` | enfiou pão na boca | "Conferiu? Não conferiu." | "Conferiu, finalmente. De boca vazia." |
| `""` | não foi ao café | nada | ele só conta a pergunta nova |

## 6. Arco do jogo inteiro
**Pergunta do Cap. 1:** o Murilo abre todos os pãezinhos às 23h50 e não escreve nada. O que ele faz acordado?

| Cap. | O que acontece com ela | O que ele revisa |
| :-- | :-- | :-- |
| 1 | Descobre que o presente chega e que o defeito não é do jogo. Põe o nome dele na caderneta. | regra, variável, tipos, lista, função |
| 2 | Conclui que o Murilo não dorme e passa a mandar ordem em vez de bom-dia: "DORME". Ele deixa de abrir por três dias. O protagonista reconhece a frase: dizia a mesma coisa ao Zeca. | campo que falta, ordenar, contar por grupo, horas |
| 3 | O protagonista chega calado, depois de ferir um amigo; ela não pergunta e cobra desculpa curta. Ele explica que campo vazio não é "não". Ela percebe que também deve uma desculpa e diz que o jogo travou. | `NULL`, `LEFT JOIN` |
| 4 | Ele conta que fez outra pergunta, "quem é gente", e nessa ela entra. Volta `ch01_dalva_rule`. Pela primeira vez ela diz para quem joga: "Eu não quero gema nenhuma." | quem volta, primeira e segunda visita |
| 5 | Ela liga em vez de mandar pão. Quarenta segundos, muito sem jeito. Às 23h50 ele está no último ônibus da faculdade e abre o presente para não dormir e perder o ponto. Não escreve porque vai mal numa matéria e não tem notícia boa. | pedido e resposta, tentar de novo com espera |
| 6 | O Murilo manda um print da mochila: guardou todos os pãezinhos e nunca usou nenhum. Travou a mochila no dia do botão que limpava tudo. Ela fica ofendida: "Pão é pra comer!" Depois põe o print no lugar do calendário. | guardar o original, versão limpa |
| 7 | Combina com o Murilo de entrar à meia-noite, na festa do jogo. Não sabe jogar e não admite. Na sexta, de manhã, está de batom novo. O protagonista só diz que vai trabalhar até tarde. | dividir a fila entre vários balcões |
| Finais | Na semana sem incidentes, conta da primeira partida da vida dela, ao lado do neto. Durou quarenta segundos. "Defeito." Pela regra antiga, agora ela conta, e ele não precisa olhar dado nenhum para saber. O Murilo chega no sábado e não aparece em cena; a almofada do banco foi lavada. A cena é igual nos 5 finais. | nenhuma matéria nova |

**Cuidado no Cap. 5:** o caso do ônibus repete o do Zeca de propósito. O protagonista percebe e não comenta em voz alta.

## 7. O que ainda falta
- Escrever as manhãs dos Caps. 2 a 7, com 1 cena por manhã em que o mapa abre.
- A cena dos finais está em [dialogue/ending-dalva.md](dialogue/ending-dalva.md) (2027-01-02).
- Retrato: concluído em 2026-12-30 (`tools/masters/dalva_master.jpg` + `dalva_neutral`, `dalva_grin`, `dalva_stern`, `dalva_quiet` no jogo; ficha em [assets.md](assets.md#dalva)).
