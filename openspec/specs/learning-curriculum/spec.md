# Especificação: Currículo e Trilha Pedagógica In-Game

## Propósito

Documentar a trilha completa de aprendizagem que o jogador precisa dominar do zero absoluto até conceitos sólidos de Engenharia de Dados, mapeando cada módulo técnico a objetivos práticos verificáveis dentro do jogo.

---

## Requisitos

### Requirement: Progressão Curricular do Zero à Engenharia de Dados (Meta: 10–15+ Horas no Jogo Completo)

O currículo do jogo DEVE cobrir 7 módulos sequenciais — começando com um **Prólogo enxuto (Cap. 0, ~20 min)** e escalando nos Arcos 1 a 6 em **15 a 18 episódios completos + Bond Events + Hub de Escritório (meta de 10 a 15+ horas de jogo completo)** — cada um conectado à contagem regressiva de 6 semanas para o **Mega Evento de 1 Ano de *Starlight Chronicles***:

| Arco | Semana / Episódios | Módulo Técnico | Trama / Mistério na PixelNeko | Sujeira / Desafio Real In-Game |
| :--- | :--- | :--- | :--- | :--- |
| **Arco 0** | Prólogo (1 ep., ~20 min) | Algoritmos e Lógica | Open House & Teste Relâmpago da Yara ("Nunca Venda Seu SSR!") | Trio visual sem digitação sobre `items`: regras `IF/ELIF/ELSE` e ordem de execução → laço `for` com acumulador → ler e consertar 2 funções Python |
| **Arco 1** | Semana 1 (2–3 eps.) | Fundamentos de Python | 1ª Semana de Estágio: logs de jogadores cheios de lixo impedem o relatório da Yara | Editor Python real (AST seguro): limpar textos, datas, dicionários, funções, classes simples (orientação a objetos) e `try/except` |
| **Arco 2** | Semana 2 (2–3 eps.) | Bancos de Dados e SQL | Suspeita de bots drenando gemas nos banners de *Starlight Chronicles* | Console SQLite real sobre `players`, `banners`, `summons`, `items` + Medidor de Servidor (`SELECT *` alerta!) |
| **Arco 3** | Semana 3 (2–3 eps.) | Análise Moderna com DuckDB | Relatório executivo de retenção e taxa de *pity* para investidores Série A | Camada analítica DuckDB em Python puro: CSV/Parquet simulados, CTEs, Window Functions e comparação de custo |
| **Arco 4** | Semana 4 (2–3 eps.) | Consumo de APIs | API de parceiro de pagamento/eventos começa a falhar e derrubar sincronização | Mock HTTP offline: `GET`/`POST`, tokens (`401`), `404`/`500`, `429` com retry, paginação e JSON aninhado |
| **Arco 5** | Semana 5 (2–3 eps.) | Engenharia de Dados & Workflows | Precisamos automatizar tudo antes da semana do Mega Evento sem rodar scripts na mão | Construtor/simulador de DAGs + Medallion (`Bronze -> Silver -> Gold`), **idempotência**, falhas parciais e qualidade |
| **Arco 6** | Semana 6 (2–3 eps. + Final) | Processamento Distribuído com Spark | **Noite do Mega Evento de 1 Ano:** 10x de tráfego simultâneo + ataque de bots em tempo real! | Simulador didático de PySpark: DataFrames, *lazy evaluation*, partições, *data skew*, *shuffle* e otimização salvando o servidor |

#### Scenario: Encadeamento de pré-requisitos entre arcos
- **GIVEN** que o jogador concluiu o Arco 1 (Python) e o Arco 2 (SQL)
- **WHEN** acessa o Arco 5 (Workflows & Engenharia de Dados)
- **THEN** os desafios DEVEM combinar conceitos anteriores (extração via Python/API + transformação SQL/analítica) em um pipeline completo da empresa

---

### Requirement: Glossário / Caderno do Estagiário In-Game

O jogo DEVE oferecer uma tela acessível a qualquer momento ("Caderno do Estagiário") que registra automaticamente os conceitos, comandos e páginas estilo *Guia Mangá* já desbloqueados pelo jogador.

#### Scenario: Consulta rápida durante um desafio técnico
- **GIVEN** que o jogador está no meio de um desafio prático de SQL ou Python
- **WHEN** abre o "Caderno do Estagiário"
- **THEN** o jogador DEVE conseguir consultar resumos visuais e exemplos dos conceitos já aprendidos sem perder o progresso do código que está escrevendo
