# AGENTS.md — Regras do Projeto Data Journey

Este arquivo define as regras permanentes de arquitetura, narrativa, processo e qualidade para qualquer agente trabalhando no repositório **Data Journey**.

---

## 1. Sobre o Projeto
- **Título de trabalho:** Data Journey
- **Gênero & Tom:** Visual Novel educativa estilo *Guia Mangá* + comédia e romance *slice-of-life* (harém, classificação **Livre / 12+**, zero conteúdo NSFW).
- **Cenário:** **PixelNeko Studios** (startup de games famosa pelo RPG Gacha **Starlight Chronicles**), em contagem regressiva de 6 semanas para o **Mega Evento de Aniversário de 1 Ano**.
- **Engine & Plataforma:** **Ren'Py 8.x (Python 3)**, PC-first (Windows/Linux/macOS), 100% offline, projetado em Python puro para portabilidade futura (Web/Android).
- **Idiomas:** Vozes das personagens em **Japonês (JA)**; UI, diálogos, enunciados e dicas em **PT-BR (base)**, **EN** e **JA**; código, variáveis, tabelas/colunas e tokens de saída sempre em **Inglês simples**.

---

## 2. Fonte Única da Verdade (OpenSpec)
Toda decisão criativa, técnica e de escopo vive em **`openspec/`**:
- Leia `openspec/config.yaml` e os specs relevantes em `openspec/specs/` antes de propor ou implementar mudanças.
- Acompanhe a mudança ativa em `openspec/changes/<change>/` (`proposal.md`, `design.md`, `specs/`, `tasks.md`).
- **Doc-Sync obrigatório:** qualquer alteração aprovada de design, narrativa, sistema ou arquitetura deve ser sincronizada no `openspec/` no mesmo turno.

---

## 3. Skills do Repositório (Usar Sempre!)
Antes de atuar em cada domínio, carregue e siga a skill correspondente em `.agents/skills/`:
1. **`game-design-gdd`** — Direção Sênior de Game Design, Ciclo de Vida (6 fases e *Stage Gates*), Pilares de Design, Core Loop, MDA, MoSCoW e Game Design Review.
2. **`storytelling-dialogue`** — Direção Sênior de Narrativa e Diálogos (*Voice Cards* / Teste do Crachá Coberto, Subtexto/Iceberg, *Boke/Tsukkomi* + The Beat, caixas curtas de 1–3 linhas e revisão obrigatória *Anti-AI-Slop*).
3. **`renpy-dev`** — Direção Técnica Sênior de Ren'Py 8.x (`define` vs `default` vs `persistent`, Screen Language seguro para rollback, isolamento em `game/engines/`, i18n, `auto_voice` e QA Gate).

> **Postura de Trabalho:** Atue como **Diretor Sênior** guiando o criador passo a passo, apresentando decisões em blocos curtos (3–4 perguntas com recomendação justificada), protegendo o escopo contra *feature creep* e respeitando os *Stage Gates*.

---

## 4. Regras Técnicas e Criativas Inegociáveis

### Arquitetura Ren'Py & Motores Python
- **Separação estrita:**
  - `game/state/` -> todas as variáveis mutáveis em `default` (Save/Load e rollback seguros); `define` apenas para constantes e objetos `Character(...)`; `persistent.*` para desbloqueios globais.
  - `game/chapters/` -> apenas narrativa, escolhas, chamadas de telas e atualizações de estado.
  - `game/screens/` -> apenas UI em Ren'Py Screen Language (com listas explícitas de parâmetros e sem computação pesada durante renderização).
  - `game/engines/` -> lógica **100% Python puro** (validadores, runners AST seguros, `sqlite3`/camada DuckDB, mock HTTP offline, simuladores de DAG e PySpark), sem dependência de `renpy.*` e testável via `unittest`/`pytest`.
- **Zero dependências externas pesadas:** nunca exigir JVM, Docker, banco externo ou binários C++ obrigatórios para o jogador.
- **Datasets Canônicos:** reutilizar consistentemente as 5 tabelas de *Starlight Chronicles* (`items`, `players`, `banners`, `summons`, `server_events`) do Arco 0 ao Arco 6.

### Padrões de Código & Boas Práticas (Obrigatórios em Todo o Repositório)
- **KISS (*Keep It Simple, Stupid*):** preferir sempre a solução mais simples, direta e legível; nunca criar abstrações especulativas ou código monolítico.
- **POO limpa onde gera valor + Save-Safe:**
  - Em `game/engines/`: usar classes pequenas e coesas (`BaseChallengeEngine(ABC)`, `ChallengeRegistry`, `*Session` ViewModels testáveis, `ProgressionService`, `GlossaryCatalog`).
  - Em `game/state/`: manter o estado persistido (`default`) em tipos primitivos (`dict`, `list`, `str`, `int`) para Save/Load e rollback imunes a quebras entre versões.
  - Em `game/screens/` e `game/chapters/`: 1 tela por arquivo e 1 episódio por arquivo (nunca scripts colossais).
- **Zero God Classes:** cada classe deve ter uma única responsabilidade bem delimitada.
- **Herança apenas por contrato/interface:** usar herança somente quando houver interface/classe base clara (ex.: `BaseChallengeEngine`); no restante, preferir composição.
- **Sem `if`s aninhados sem necessidade:** usar *early returns* (*guard clauses*), funções auxiliares curtas e tabelas de despacho (*lookup dicts/tuples*) em vez de pirâmides condicionais.
- **Zero magic strings e magic numbers (nunca):** toda constante de regra, limite, status, ação, raridade ou código de erro deve ser declarada como constante nomeada em maiúsculas (ou `Enum`) e reutilizada em código e testes.
- **Loops claros e nomes autodescritivos:** variáveis, parâmetros e métodos devem deixar a intenção óbvia na leitura, sem abreviações crípticas ou loops obscuros.
- **Docstrings nas funções e classes cruciais:** documentar propósito, contrato e invariantes em toda interface, serviço, motor, sessão e helper central.
- **100% da lógica testável em `tests/`:** nenhuma regra de negócio, validação ou lógica de interação de tela pode ficar presa em `.rpy` sem testes automatizados em `unittest`.

### Idiomas, Vozes e Assets
- **Tipografia:** usar **`M PLUS 1p`** (OFL, cobertura completa PT-BR + EN + Hiragana/Katakana/Kanji) e fonte monoespaçada para código/tabelas.
- **i18n desde o Dia 1:** envolver textos de UI em `_("...")`, manter traduções em `game/tl/english/` e `game/tl/japanese/` e localizar enunciados/dicas/feedback nos motores em `pt_br`, `en` e `ja`.
- **Produção escalonada:** escrever e validar primeiro em **PT-BR** com placeholders padronizados e clipes curtos de voz JP (`game/audio/voice/<personagem>_<tag>.ogg`); traduzir EN/JA e finalizar arte/dublagem integral apenas após *script freeze*.
- **Paleta oficial (Mangá Moderno Colorido):** papel `#FAF6EE`, tinta `#1A233A`, ciano `#38BDF8`, rosa `#F472B6`, dourado SSR `#FACC15`, Notebook escuro `#161B26`.
- **Placeholders substituíveis:** usar sempre os caminhos definitivos definidos em `openspec/specs/manga-assets-pipeline/spec.md` e registrar licenças de terceiros em `CREDITS.md`.

### Narrativa & Didática
- **Tronco Comum + Bond Events + Finais no Encerramento:** todos os 7 arcos técnicos correm na linha principal; afinidade (Ranks 1–5) libera *Bond Events* e define o final.
- **Zero punição / Zero beco sem saída:** todo desafio tem feedback cômico em personagem, dicas progressivas em 3 níveis e Maestria `S / A / B` sem Game Over.
- **Respeitar os *Voice Cards*** de Yara, Lia e do Protagonista em `openspec/specs/narrative-and-characters/spec.md`.

---

## 5. QA Gate Obrigatório (Ao Implementar Código)
Antes de marcar qualquer tarefa técnica como concluída:
1. Rodar testes unitários Python em `game/engines/` (incluindo entradas inválidas e casos de borda).
2. Rodar `renpy lint` (via CLI ou Launcher) quando o Ren'Py SDK estiver configurado.
3. Validar Save/Load, rollback após telas modais e ausência de farm infinito de afinidade.
4. Atualizar `openspec/changes/<change>/tasks.md` e os specs afetados.
