# Delta Spec: Capítulo 0 — Prólogo Jogável (Vertical Slice)

## ADDED Requirements

### Requirement: Cena de Abertura, Escolha de Nome e Primeiro Encontro com Yara e Lia

O Capítulo 0 DEVE permitir que o jogador escolha o nome do protagonista, apresentá-lo chegando ao **Dia de Open House / Entrevista** da **PixelNeko Studios** como fã nº 1 de *Starlight Chronicles* (mas sem nenhum conhecimento técnico), estabelecer o tom de comédia/romance *slice-of-life*, introduzir **Yara** (com seu visual marcante e dualidade sarcástica/carinhosa) e apresentar **Lia** (Dev Python energética, caótica e viciada em gambiarras) que o acolhe quando a Yara o esnoba.

#### Scenario: Início do Prólogo no Open House da PixelNeko Studios
- **GIVEN** que o jogador clica em "Novo Jogo" no menu principal do Ren'Py
- **WHEN** o Capítulo 0 (`ch00_prologue`) inicia
- **THEN** o jogo DEVE solicitar o nome do protagonista (com um nome padrão sugerido caso o jogador deixe em branco)
- **AND** DEVE encenar a gafe cômica do protagonista no Open House/entrevista na frente da Yara, levando-a a propor um "teste relâmpago" duvidando que ele consiga resolver
- **AND** **Lia** DEVE entrar em cena como contraste acolhedor e cômico (defendendo o protagonista e brincando com o perfeccionismo da Yara)
- **AND** o jogo DEVE oferecer ao menos uma escolha de diálogo que impacta a reação imediata e a afinidade inicial com a Yara e/ou a Lia

---

### Requirement: Primeira Explicação Visual Estilo Guia Mangá

O Capítulo 0 DEVE incluir uma sequência curta (3 a 5 telas) explicando o primeiro conceito técnico (**Algoritmo = Entrada -> Regras de Decisão -> Saída**) usando o contexto do **Filtro de Mochila / Raridade** de *Starlight Chronicles* com humor e apoio visual em painel estilo mangá.

#### Scenario: Desbloqueio do primeiro conceito no Caderno do Estagiário
- **GIVEN** que o jogador completa a sequência de explicação estilo *Guia Mangá* no Capítulo 0
- **WHEN** a explicação termina
- **THEN** o conceito DEVE ser registrado automaticamente no "Caderno do Estagiário" (`unlocked_notes`)
- **AND** o jogador DEVE conseguir reabrir o Caderno para revisar a explicação antes ou durante o desafio

---

### Requirement: Primeiro Desafio Prático In-Game Funcional (Filtro de Mochila / Raridade em Blocos Visuais)

O Capítulo 0 DEVE conter 1 desafio prático interativo na tela do "Notebook do Estagiário" usando **blocos/regras clicáveis visuais (`IF / ELSE`)** — sem exigir digitação de código Python ainda — onde o jogador configura o **Filtro de Mochila / Raridade** de *Starlight Chronicles* usando os códigos padrão em inglês (`"SELL"`, `"KEEP"`, `"LOCK_SSR"`) sobre a coluna `rarity` (`"C"`, `"R"`, `"SR"`, `"SSR"`) para impedir que jogadores vendam itens lendários por acidente.

#### Scenario: Tentativa incorreta com feedback cômico e dica
- **GIVEN** que o jogador está no desafio do Capítulo 0
- **WHEN** submete uma solução incorreta
- **THEN** o motor DEVE identificar o erro sem travar o jogo
- **AND** a Sênior DEVE exibir uma reação bem-humorada e liberar o acesso à dica progressiva

#### Scenario: Resolução bem-sucedida e fechamento do Prólogo
- **GIVEN** que o jogador submete uma solução que passa na validação do desafio do Capítulo 0
- **WHEN** o resultado positivo é confirmado
- **THEN** o jogo DEVE retornar à cena de Visual Novel com celebração/comédia da Sênior
- **AND** a afinidade do jogador DEVE ser atualizada conforme o desempenho/escolhas
- **AND** o Capítulo 0 DEVE encerrar com um gancho narrativo para o Capítulo 1 (Arco 1: Python)
