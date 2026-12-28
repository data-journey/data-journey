# Especificação: Narrativa, Elenco e Sistema de Afinidade

## Propósito

Definir a premissa narrativa, o tom de comédia/romance, o elenco de personagens com função didática (dinâmica harém inspirada no *Guia Mangá*) e a progressão de carreira e relacionamento do protagonista em **Data Journey**.

---

## Requisitos

### Requirement: Premissa, Cenário e Identidade Narrativa

O jogo DEVE colocar o jogador no papel de uma pessoa sem nenhum conhecimento prévio em tecnologia ou dados — mas fã apaixonada pelo RPG Gacha **Starlight Chronicles** — que deseja conquistar uma vaga de estágio de dados na **PixelNeko Studios**, em tom de **comédia e romance slice-of-life**. Todo o conteúdo técnico DEVE ser aprendido dentro da narrativa usando problemas e dados ligados ao universo de *Starlight Chronicles* (invocações/banners gacha, taxas de drop SSR, sistema de *pity*, economia de gemas, guildas e logs de servidor) e explicações visuais no estilo *Guia Mangá*.

#### Scenario: Início da jornada com nome personalizado e conhecimento zero
- **GIVEN** que o jogador inicia uma nova partida no Capítulo 0
- **WHEN** a introdução solicita a identidade do protagonista (personagem masculino, pronomes `ele/dele`)
- **THEN** o jogo DEVE permitir que o jogador escolha o nome do protagonista (com nome padrão sugerido)
- **AND** a narrativa DEVE assumir zero conhecimento técnico prévio do jogador
- **AND** todos os termos técnicos introduzidos DEVEM ser explicados de forma acessível com analogias visuais no estilo *Guia Mangá*

---

### Requirement: Elenco de Mentoras com Função Didática (Dinâmica Harém)

O elenco principal DEVE associar cada interesse romântico/mentora a um pilar técnico específico da Engenharia de Dados na **PixelNeko Studios**, permitindo que o jogador construa vínculo afetivo enquanto memoriza os conceitos por personalidade.

| Papel no Elenco | Nome / Arquétipo | Visual Base (Guia para Sprites) | Especialidade Técnica | Papel na História |
| :--- | :--- | :--- | :--- | :--- |
| **A Sênior (Crush Principal)** | **Yara** — Engenheira de Dados Sênior / Tech Lead; descolada, afiada e sarcástica; oscila entre esnobar o novato e, no fundo, gostar muito dele e torcer pelo seu sucesso (*tsundere* slice-of-life) | Rabo de cavalo alto, fone de ouvido no pescoço, jaqueta estilosa de startup sobre look casual tech; expressões MVP: `neutral`, `smug`, `blush`, `shock`, `explaining`, `happy` | Arquitetura de Dados, Boas Práticas, Workflows e Spark | Principal motivação emocional do protagonista; aplica o teste relâmpago no Cap. 0 e define o padrão de excelência da PixelNeko |
| **A Dev Python / Backend** | **Lia** *(estreia no Cap. 0)* — Energética, engraçada, caótica, gamer raiz, viciada em café e em gambiarras em Python que misteriosamente funcionam | Mecha colorida no cabelo, camisa xadrez aberta, notebook coberto de adesivos; expressões MVP: `neutral`, `excited`, `grin`, `panic`, `explaining` | Algoritmos, Lógica, Python e Consumo de APIs | Faz o contraponto cômico perfeito à perfeccionista Yara no Cap. 0 acolhendo o protagonista e salva ele nos primeiros perrengues de lógica, código, JSON e APIs |
| **A Especialista em Dados / DBA** | **Íris** *(estreia no Cap. 3)* — Perfeccionista, organizada, entra em pânico com queries ruins | Chanel reto cor de cobre, óculos redondos de latão, cardigã mostarda abotoado, etiquetas num cordão (ficha em `story-script/assets.md`) | Modelagem, Bancos de Dados, SQL e DuckDB | Garante integridade dos dados de jogadores e economia de gemas; reage com humor a erros clássicos (ex.: `SELECT *`, `DELETE` sem `WHERE`) |
| **A Engenheira de Analytics / Orquestração** | **Maya** *(já era da empresa, em remoto; estreia presencial no Cap. 4)* — Calma, criativa e sistêmica | Alta, trança lilás longa e frouxa, casaco azul-claro aberto, olhos de sono (ficha em `story-script/assets.md`) | Análise, Pipelines, Qualidade de Dados e Orquestração (DAGs) | Ajuda o protagonista a conectar todas as peças em fluxos automatizados de telemetria de *Starlight Chronicles* |

#### Scenario: Associação de mentora ao tema do capítulo
- **GIVEN** que um capítulo introduz um novo pilar técnico (ex.: SQL/DuckDB ou APIs)
- **WHEN** ocorre o momento de mentoria do capítulo
- **THEN** a personagem especialista daquele pilar DEVE liderar a explicação técnica e reagir às tentativas do jogador
- **AND** o jogo PODE introduzir o elenco gradualmente ao longo dos episódios (não exigindo todas as personagens desde o Capítulo 0)

---

### Requirement: Arco Dramático Principal (O Mistério do Mega Evento de 1 Ano)

Além da comédia *slice-of-life* cotidiana, a campanha principal DEVE ser amarrada por uma trama maior contínua ao longo das **7 Semanas de Estágio** (1 capítulo por semana):
- A **PixelNeko Studios** está na contagem regressiva para o **Mega Evento de Aniversário de 1 Ano de *Starlight Chronicles*** — marco decisivo para a sobrevivência/investimento Série A da startup e para a efetivação do protagonista como Engenheiro de Dados Júnior.
- A partir dos Arcos 1–2, o protagonista e o time descobrem **anomalias reais escondidas nos dados**: contas bot drenando a economia de gemas, divergências misteriosas nas taxas de drop/retenção, APIs de parceiros caindo sob pico de tráfego e o risco de colapso total dos servidores na noite do evento.
- **A verdade do mistério (aprovada pelo criador em 2026-12-27):** uma rede de fora que revende gemas cria contas em massa, pega o bônus de boas-vindas e some. Muita conta nova que nunca volta derruba a retenção: é a "outra metade" da queda do Cap. 0. A porta aberta é do próprio time: um código colado pela Lia (o Ctrl+V) e aprovado às pressas pela Yara. **Não há vilão dentro do time.**
- **O que está em jogo para o protagonista:** a primeira semana é um **teste**; o contrato de estágio sai na sexta-feira.
- Cada arco técnico (Python -> SQL -> DuckDB -> APIs -> Workflows -> Spark) DEVE funcionar como **um passo real da investigação e da construção da plataforma de dados** que salva o Mega Evento.

#### Scenario: Conexão de cada arco técnico à trama principal
- **GIVEN** que o jogador conclui o "Incidente de Sexta-Feira às 17h" de qualquer capítulo (1 a 7)
- **WHEN** o resultado do desafio é analisado pela equipe
- **THEN** os dados descobertos DEVEM revelar uma nova pista ou marco concreto rumo ao Mega Evento de 1 Ano, mantendo motivação narrativa contínua até o final do jogo

---

### Requirement: Profundidade Emocional e Arcos Pessoais do Elenco (Além de Pontos de Afinidade)

Para que o romance e a dinâmica de harém tenham peso emocional genuíno, cada mentora DEVE possuir um **conflito pessoal humano** ligado diretamente à sua relação com trabalho e tecnologia, desenvolvido nos *Bond Events* (Ranks 1–5):
- **Yara (Armadura de Perfeccionismo):** Em uma empresa anterior, confiou em um código mal revisado que derrubou um sistema crítico em produção e quase encerrou sua carreira. Desde então, esnoba novatos e exige excelência rígida para se proteger — seu arco emocional com o protagonista é voltar a confiar em um parceiro e permitir que alguém quebre essa armadura.
- **Lia (Síndrome do Impostor sob Humor Caótico):** Esconde o medo constante de "não ser boa o bastante perto da genialidade da Yara" por trás de hiperatividade, café e gambiarras rápidas — seu arco emocional é descobrir seu valor único como engenheira criativa e aprender a brilhar em dupla com o protagonista.
- **Íris (Medo de Ser Esquecida):** Mudou muito de cidade e acha que quem não deixa registro é esquecido; por isso nunca apaga nada — seu arco é confiar que as pessoas ficam mesmo sem recibo.
- **Maya (Medo de Escolher Errado):** Fez o relatório antigo com o número inflado e pôs a dúvida só em uma nota de rodapé. Responde com um dado quando perguntam o que ela quer — seu arco é dizer "eu quero".
- Vozes, medos e fatos de Íris e Maya: `story-script/spec.md`, seções 2 e 3.

---

### Requirement: Bíblia de Voz (Voice Cards) e Clipes Curtos de Voz em Japonês

Todo diálogo do jogo DEVE passar no *Teste do Crachá Coberto* (reconhecer quem fala na primeira frase sem olhar o nome) e acoplar reações-chave a clipes curtos de voz em japonês (`game/audio/voice/`).

#### Voice Card — Yara (Sênior / Tech Lead de Dados)
- **Ritmo & Tamanho de Frase:** Frases curtas, afiadas e bem pontuadas; usa pausas secas (`"..."`) antes de ironias.
- **Tom & Humor:** Sarcasmo técnico elegante de startup; esnoba superficialidade, mas respeita esforço genuíno.
- **Armadura Emocional (Subtexto):** Quando fica impressionada ou corada, **nunca** elogia de forma melosa — ajeita o fone de ouvido no pescoço, desvia o olhar pro monitor e disfarça elogiando um detalhe técnico (*"...Hmph. Sorte de principiante. Chega às nove amanhã."*).
- **Metáforas Favoritas:** Arquitetura, gargalos, custo de servidor, produção pegando fogo, SLA.
- **Nunca Diz:** Elogios açucarados diretos, explicações robóticas estilo apostila ou gírias exageradas de internet.

#### Voice Card — Lia (Dev Python / Backend)
- **Ritmo & Tamanho de Frase:** Acelerado, empolgado, frases emendadas (`—`, `!`), entra interrompendo silêncios tensos.
- **Tom & Humor:** Caótica, acolhedora, gamer raiz e orgulhosa de suas gambiarras em Python (até a Yara aparecer atrás da cadeira dela).
- **Armadura Emocional (Subtexto):** Usa piadas e café duplo para animar o ambiente e defender o protagonista quando a Yara aperta demais.
- **Metáforas Favoritas:** Drops de RPG gacha, buffs/debuffs, café como mana, código "segurado com fita isolante".
- **Nunca Diz:** Frases frias, formais ou corporativas demais.

#### Voice Card — Protagonista (Masculino, Nome Editável — Padrão `Ren`)
- **Ritmo & Tamanho de Frase:** Monólogo interno rápido e autoconsciente (*Tsukkomi* mental); falas externas sinceras e às vezes impulsivas (gerando o *Boke* cômico).
- **Tom & Humor:** Sabe que está completamente fora da zona de conforto em tecnologia, mas compensa com conhecimento enciclopédico de *Starlight Chronicles* e cara de pau para impressionar a Yara.
- **Metáforas Favoritas:** Gacha e MMO do começo ao fim do jogo: banner, *pity*, raid, guilda, *tier list*, patch.
- **Nunca Diz:** Jargão técnico avançado antes de aprendê-lo em cena.

#### Tabela Fechada de Clipes Curtos de Voz JP (MVP — Capítulo 0 e Arcos Iniciais)
Cada arquivo segue `game/audio/voice/<personagem>_<tag>.ogg` (produzível no protótipo via VOICEVOX ou gravação curta):

| Tag de Áudio | Yara (`yara_*.ogg`) | Lia (`lia_*.ogg`) | Uso em Cena |
| :--- | :--- | :--- | :--- |
| `hmph` / `smug` | *"Hmph..."* / *"Fuuun..."* | *"Ehehe~"* | Provocação / sorriso confiante |
| `shock` | *"Ha?! Maji de?!"* | *"GYAAAH! / Eeeh?!"* | Erro crítico (ex.: vender SSR) |
| `blush` | *"Be-betsu ni..."* / *"Chotto..."* | *"Uwaa, tereru naa~"* | Elogio inesperado / constrangimento |
| `sigh` | *"Haa... yare yare."* | *"Uuu... kōhī tarinai..."* | Cansaço cômico / desespero leve |
| `explain` | *"Kiite." / "Ii?"* | *"Hora, mite mite!"* | Início de explicação Guia Mangá |
| `approve` | *"Maa... warukunai."* | *"Yatta!! Sugoi jan!"* | Acerto no desafio / aprovação |
| `wait` | *"Chotto matte."* | *"Matte matte matte!"* | Interrupção rápida (`{nw}`) |
| `greet` | *"Ohayou."* | *"Yaho~!"* | Entrada em cena / início do dia |
| `tease` | *"Hontou ni?"* | *"Nani sore, ukeru!"* | Banter cômico no escritório |
| `think` | *"Uun..."* | *"Eeto ne..."* | Analisando um dado ou bug |

#### Scenario: Validação de identidade de voz e gatilho de clipe JP
- **GIVEN** que uma fala de Yara ou Lia é escrita no roteiro do capítulo
- **WHEN** a cena é revisada pelo checklist de storytelling
- **THEN** o texto DEVE respeitar o *Voice Card* da personagem (passando no Teste do Crachá Coberto)
- **AND** momentos emocionais ou cômicos-chave DEVEM referenciar uma tag da tabela de clipes JP (sem falhar caso o arquivo `.ogg` ainda não exista durante o protótipo)

---

### Requirement: Sistema de Afinidade, Estrutura de Rotas (Tronco Comum) e Eventos Extras

O sistema DEVE seguir a arquitetura **Tronco Comum + Bond Events + Finais no Encerramento**, mantendo classificação indicativa **Livre / 12+** (*slice-of-life* fofo e comédia corporativa, sem conteúdo NSFW):
- **Tronco Comum:** todos os 7 arcos técnicos acontecem na mesma narrativa principal para garantir que 100% dos jogadores aprendam todo o currículo e convivam com todas as mentoras.
- **Bond Events (Eventos de Afinidade):** pontos de afinidade por personagem desbloqueiam cenas extras curtas (3–5 min: almoço, café, estudo pós-expediente) e reações exclusivas (incluindo ciúmes cômicos da Yara).
- **Finais Múltiplos no Encerramento:** apenas no desfecho do estágio (Efetivação Júnior) o jogo ramifica: o jogador escolhe entre as mentoras com Rank 4 ou mais, ou o final cômico de equipe (regra em `progression-and-affinity/spec.md`). São **5 finais**: 1 para cada uma das 4 mentoras e 1 de equipe (2026-12-27).

#### Scenario: Ganho de afinidade por escolha social
- **GIVEN** que uma cena do Cap. 1 em diante oferece uma escolha com pontos
- **WHEN** o jogador escolhe com qual personagem almoçar, tomar café ou estudar após o expediente
- **THEN** o sistema DEVE incrementar a afinidade com a personagem correspondente
- **AND** atingir limiares de afinidade DEVE desbloquear *Bond Events* opcionais e variações de diálogo no estilo harém/comédia sem bifurcar o currículo técnico principal

---

### Requirement: Progressão de Cargo do Protagonista

O protagonista DEVE evoluir formalmente de cargo conforme conclui os arcos técnicos do jogo, refletindo sua evolução real de conhecimento.

Progressão planejada:
1. **Curioso / Aspirante Zero** (Prólogo / Algoritmos)
2. **Candidato Preparado** (Cap. 1, a semana de teste)
3. **Estagiário Sobrevivente** (assina o contrato no 1.9; Caps. 2 a 5)
4. **Estagiário Destaque** (Caps. 6 e 7)
5. **Efetivado Júnior** (cena da efetivação, nos finais)

#### Scenario: Promoção ao concluir um arco
- **GIVEN** que o jogador conclui todos os desafios obrigatórios de um arco de aprendizado
- **WHEN** o evento de fechamento do arco é exibido
- **THEN** o título/cargo do protagonista no perfil do jogo DEVE ser atualizado para o próximo nível
- **AND** a empresa e a Sênior DEVEM reconhecer essa evolução em cena
