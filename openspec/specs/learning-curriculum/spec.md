# Especificação: Currículo e Trilha Pedagógica In-Game

## Propósito

Documentar a trilha completa de aprendizagem que o jogador precisa dominar do zero absoluto até conceitos sólidos de Engenharia de Dados, mapeando cada módulo técnico a objetivos práticos verificáveis dentro do jogo.

---

## Requisitos

### Requirement: Progressão Curricular do Zero à Engenharia de Dados (49 Episódios mais os Finais)

O currículo do jogo DEVE ir do **Prólogo enxuto (Cap. 0, ~20 min)** até o fim dos Caps. 1 a 7, em **49 episódios mais os finais, Bond Events e Hub de Escritório**, com 1 capítulo por semana na contagem regressiva de 7 semanas para o **Mega Evento de 1 Ano de *Starlight Chronicles***. A duração segue o conteúdo: conceito não é cortado para caber em horas. O conceito de cada desafio está em `story-script/spec.md`, seção 8.

| Capítulo | Semana / Episódios | Módulo Técnico | Trama / Mistério na PixelNeko | Desafio Real In-Game |
| :--- | :--- | :--- | :--- | :--- |
| **Cap. 0** | Open House (1 ep.) | Algoritmos e Lógica | Teste Relâmpago da Yara ("Nunca Venda Seu SSR!"); o botão explica só metade da queda | Trio visual sem digitação sobre `items`: regras `IF/ELIF/ELSE` e ordem de execução → laço `for` com acumulador → ler e consertar 2 funções Python |
| **Cap. 1** | Semana 1 (9 eps.) | Python até funções | Com os dados limpos, há menos gente do que se pensava | Código digitado em degraus (AST seguro): texto, tipos, listas, `for`, dicionários, funções e teste |
| **Cap. 2** | Semana 2 (9 eps.) | Python avançado | Contas do mesmo segundo pegam o bônus e somem: bots | `try/except`, ordenação, *comprehension*, módulos, datas, CSV/JSON simulados e orientação a objetos |
| **Cap. 3** | Semana 3 (8 eps.) | Bancos de Dados e SQL | As gemas vão parar em 12 contas: é revenda | SQL sobre `players`, `banners`, `summons`, `items`, com Medidor de Servidor (`SELECT *` alerta!) |
| **Cap. 4** | Semana 4 (5 eps.) | Análise Moderna com DuckDB | **Virada:** o número prometido aos investidores está inflado | CSV/Parquet simulados, CTEs, *window functions*, retenção e plano de execução |
| **Cap. 5** | Semana 5 (5 eps.) | Consumo de APIs | **Virada:** a porta é o nosso bônus sem limite, o Ctrl+V | Mock HTTP offline: `GET`/`POST`, tokens (`401`), `4xx`/`5xx`, `while`, paginação, `429` com espera e envio sem duplicar |
| **Cap. 6** | Semana 6 (6 eps.) | Engenharia de Dados & Workflows | **Fundo do poço:** reprocessar paga em dobro; a Yara quer assumir a culpa sozinha | Simulador de DAGs, Medallion (`Bronze -> Silver -> Gold`), **idempotência**, qualidade e alertas |
| **Cap. 7** | Semana 7 (7 eps. + finais) | Processamento Distribuído com Spark | **Noite do Mega Evento de 1 Ano:** ataque de bots em tempo real | Simulador didático de PySpark: *lazy evaluation*, partições, *data skew*, *shuffle*, `join` e otimização |

**Arco técnico x capítulo:** outros specs numeram por arco técnico. Arco 0 = Cap. 0; Arco 1 (Python) = Caps. 1 e 2; Arco 2 (SQL) = Cap. 3; Arco 3 (DuckDB) = Cap. 4; Arco 4 (APIs) = Cap. 5; Arco 5 (Workflows) = Cap. 6; Arco 6 (Spark) = Cap. 7.

#### Scenario: Encadeamento de pré-requisitos entre arcos
- **GIVEN** que o jogador concluiu os Caps. 1 e 2 (Python) e o Cap. 3 (SQL)
- **WHEN** acessa o Cap. 6 (Workflows & Engenharia de Dados)
- **THEN** os desafios DEVEM combinar conceitos anteriores (extração via Python/API + transformação SQL/analítica) em um pipeline completo da empresa

#### Scenario: Um conceito novo por desafio
- **GIVEN** um desafio que ensina a chave única com `CREATE TABLE` e `INSERT` na tela
- **WHEN** o jogador o resolve
- **THEN** ele DEVE decidir só a chave, porque o resto já vem escrito e explicado
- **AND** os conceitos de apoio (`story-script/spec.md`, seção 8) DEVEM entrar no Caderno no fim do episódio, sem valer Rank

---

### Requirement: Glossário / Caderno do Estagiário In-Game

O jogo DEVE oferecer uma tela acessível a qualquer momento ("Caderno do Estagiário") que registra automaticamente os conceitos, comandos e páginas estilo *Guia Mangá* já desbloqueados pelo jogador.

#### Scenario: Consulta rápida durante um desafio técnico
- **GIVEN** que o jogador está no meio de um desafio prático de SQL ou Python
- **WHEN** abre o "Caderno do Estagiário"
- **THEN** o jogador DEVE conseguir consultar resumos visuais e exemplos dos conceitos já aprendidos sem perder o progresso do código que está escrevendo
