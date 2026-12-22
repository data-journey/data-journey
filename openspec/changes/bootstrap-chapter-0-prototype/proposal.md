# Proposta: Bootstrap do Projeto e Vertical Slice do Capítulo 0 (Prólogo)

## Por quê

Construir um jogo educativo completo cobrindo Algoritmos, Python, SQL, DuckDB, APIs, Workflows e Spark junto com um enredo de Visual Novel/Harém é um projeto grande — especialmente para quem está começando em game design, storytelling e Ren'Py.

O maior risco nesse momento é tentar escrever toda a história ou implementar todos os motores de uma vez e travar antes de ver o jogo rodando. Para evitar isso, vamos iniciar com um **Vertical Slice jogável (Capítulo 0 — Prólogo)** de ~10 minutos que valida todos os pilares centrais do jogo em escala reduzida.

## O que muda

Esta mudança estabelece a fundação do projeto **Data Journey** no Ren'Py e entrega o primeiro capítulo jogável de ponta a ponta:

1. **Definição inicial do GDD do Prólogo:** nome da empresa fictícia, tom da comédia/romance, ficha do protagonista, ficha da Sênior (crush principal) e de 1–2 personagens iniciais.
2. **Estrutura base do projeto Ren'Py:** organização modular de pastas separando roteiro (`.rpy`), motores Python (`game/engines/`), telas UI (`game/screens/`) e assets (`game/images/`, `game/audio/`).
3. **Sistemas centrais mínimos (MVP):**
   - Estado do jogador (afinidade por personagem, cargo atual, progresso de capítulos);
   - Tela de explicação visual estilo *Guia Mangá*;
   - Primeira versão do "Notebook do Estagiário" com 1 desafio prático funcional (Algoritmos / primeiro exercício de lógica/Python);
   - Caderno do Estagiário (glossário inicial com os conceitos do Prólogo).
4. **Capítulo 0 jogável com placeholders:** introdução cômica, primeiro encontro com a Sênior, explicação visual e desafio prático completo.

## Fora de escopo (nesta mudança)

- Implementação completa dos motores de SQL/DuckDB, Mock de APIs, Workflows (DAGs) e simulador de PySpark (cada um será uma mudança dedicada no OpenSpec nos próximos arcos).
- Produção dos assets finais ilustrados de todos os personagens e cenários (usaremos placeholders padronizados primeiro).
- Rotas finais de romance e capítulos posteriores ao Prólogo.

## Capacidades impactadas

- **Nova capacidade (delta):** `chapter-0-prologue`
- **Referências vivas utilizadas:** `narrative-and-characters`, `chapter-gameplay-loop`, `learning-curriculum`, `in-game-tech-engines`, `manga-assets-pipeline`
