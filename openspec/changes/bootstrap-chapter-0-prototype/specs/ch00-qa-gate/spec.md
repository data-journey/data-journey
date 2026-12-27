# Delta Spec: Etapa Fase 4A — QA Gate do Vertical Slice (`ch00-qa-gate` / Gate 3A)

## Propósito

Definir o protocolo objetivo e verificável de **QA Automatizado + QA Manual** (Task `4.3`) obrigatório para aprovar o **Gate 3A (Vertical Slice Jogável do Capítulo 0)** sem soft-locks, sem quebra de Save/Load, sem farm infinito e sem regressões.

---

## ADDED Requirements

### Requirement: Verificação Automatizada Obrigatória (Python `unittest` + Ren'Py `Lint`)

Antes de declarar o Gate 3A aprovado, o projeto DEVE passar com 100% de sucesso em:
1. `python -m unittest discover -s tests -v` — **0 falhas / 0 erros** cobrindo todos os motores, sessões (`BackpackFilterSession`, `MangaDeckSession`), glossário e progressão anti-farm.
2. **Ren'Py `Checar Script (Lint)`** — **0 erros e 0 avisos** (incluindo `config.check_conflicting_properties = True`).
3. **Auditoria de Padrões de Código (`AGENTS.md`):** revisar o `git diff` confirmando KISS, zero magic strings/numbers, sem `if`s aninhados desnecessários, sem God Classes, docstrings nas funções cruciais e nenhuma regra de negócio presa em `.rpy` sem teste em `tests/`.

#### Scenario: Regressão detectada antes do fechamento do Gate 3A
- **GIVEN** que qualquer teste unitário falha ou o `Ren'Py Lint` reporta aviso/erro
- **WHEN** o QA Gate 3A é avaliado
- **THEN** o Gate 3A DEVE permanecer bloqueado até todas as falhas e avisos serem zerados

---

### Requirement: Checklist Manual de Funcionalidades, Erros Diagnósticos e Acessibilidade

O criador DEVE executar e aprovar todos os 10 cenários manuais abaixo no **Ren'Py Launcher (`Executar Projeto`)**:

| # | Caso de Teste Manual | Comportamento Obrigatório Esperado |
| :--- | :--- | :--- |
| **QA-01** | **Crachá de Nome (Bordas & Teclado)** | Testar campo vazio / só espaços (vira `"Ren"`), texto > 16 caracteres (trunca em 16) e confirmação tanto pelo botão quanto pela tecla **`Enter`** (`K_RETURN`/`K_KP_ENTER`). |
| **QA-02** | **Erros Diagnósticos no Desafio** | (a) Rodar o rascunho inicial `[C→SELL, ELSE→SELL, R→KEEP]` → `ELSE_BEFORE_IF`, com a linha do `else` marcada; (b) descer o `else` para o fim e testar → `SSR_SOLD` com Yara `shock` + shake visual (e `Moonlight Bow (SR)` também em `FAIL`, forçando descobrir `rarity in ("R", "SR")`); (c) Remover cobertura de `"C"` → `UNMATCHED_ITEM` com Lia `panic`. |
| **QA-03** | **Trava `_dirty`, Rótulo de Dica & Anti-Vazamento** | Passar 5/5 (habilita `Entregar ✓`) → alterar uma regra sem retestar (`Entregar ✓` DEVE desabilitar imediatamente). Testar dicas 1 → 2 → 3 confirmando aviso explícito de `Rank B` antes do Nível 3, retrato sincronizado (Lia 1/3, Yara 2), `Restaurar` (pede confirmação) preservando as dicas já vistas, `Rever dica` sem gastar outra e Caderno sem vazar a solução literal. |
| **QA-04** | **Caderno + Rever Painéis no Desafio & no Replay** | Editar regras no `laptop_challenge` → abrir `[Caderno]` → abrir **`Rever Painéis`** na Aba 1 (`manga_panel` overlay `zorder 130`) e fechar → fechar Caderno → confirmar rascunho intacto e desafio aberto. **Com o Caderno aberto dentro do desafio, girar a roda do mouse e apertar `PageUp`:** nada volta, e rascunho, dicas e tentativas continuam iguais. Repetir abrindo `[Caderno]` **dentro de um Replay (`zorder 115`)** confirmando que o Caderno (`zorder 120`) abre **na frente** sem soft-lock. |
| **QA-05** | **Save/Load em 3 Pontos Críticos** | Salvar, fechar o jogo e recarregar: (1) antes da Escolha 1, (2) logo após desbloquear o Caderno, (3) logo após concluir o desafio. Apagar um save pela tela de carregar também funciona. Verificar que nome, afinidade, cargo, `known_mentors` e `challenge_mastery` carregam intactos. |
| **QA-06** | **Rollback Pós-Modais & Anti-Farm** | Usar `Voltar` / `Scroll Up` após `manga_panel` sem crash. Depois de entregar um desafio, voltar fica **bloqueado de propósito** (impede refazer com as dicas zeradas). Em seguida, rejogar `ch00_backpack_filter` pelo Caderno fora do desafio e confirmar que o teto de afinidade (`+2` máx.) nunca é ultrapassado e o `affinity_toast` (`zorder 140`) aparece acima quando há diferença `+1` (só acontece se o desafio 1 foi feito em Rank B). **Limite aceito:** no meio de uma cena, o Rank do replay só fica garantido no save depois de avançar uma fala. |
| **QA-07** | **Acessibilidade, Ritmo & Troca de Idioma UI** | Ativar *"Reduzir Movimento"* (confirmar ausência de `vpunch` e shake), desativar *"Aviso de Afinidade"*, conferir `Testar som` e `Silenciar tudo`, alternar idioma PT-BR ↔ EN ↔ **JA** confirmando atualização de dicas/slides/UI (em JA, conferir o Notebook inteiro e a fonte mono: nenhum `□`), ligar o Self-Voicing (tecla `v`) num painel do Guia Mangá, verificar coluna `Esperado` + rótulos `✓ PASS` / `✗ FAIL` e anotar o tempo (só registro: o corte de duração é do Gate 3B; alvo: **~20 min** total, **até ~12 min** no trio da Batida 3). |
| **QA-08** | **Trio de Desafios** | Concluir os 3 em sequência. Antes do 3º, responder ao pedido da Lia: a fala dela logo depois do desafio 3 combina com a resposta, e a afinidade não muda. Em cada um: Esc abre o menu do jogo; salvar e carregar sem recriar a sessão; roda do mouse e `PageUp` não fazem nada (também com o Caderno aberto), sem duplicar afinidade. Conferir o menu rápido entre os desafios. O card final mostra o Rank de cada desafio. |
| **QA-09** | **Cartão de Missão** | Na 1ª entrada o cartão abre sozinho; na 2ª (replay ou treino já visto) não abre; o botão `Missão` reabre. Esc e clique direito fecham. Salvar logo depois de fechar e recarregar: o cartão não volta a abrir. |
| **QA-10** | **Menu Desafios / Treino** | O menu só libera depois de terminar o Prólogo. Os 5 desafios abrem, e só os 2 extras pagam pontos. `Sair do treino` e Esc perguntam antes se há algo a perder e não gravam Rank. Concluir e continuar um save que terminou o Prólogo: toast certo, 1 vez só. Novo Jogo começa com afinidade 0 e só recebe os pontos no fim do Prólogo. |

#### Scenario: Aprovação oficial do Gate 3A (Vertical Slice Jogável)
- **GIVEN** que `unittest`, `Ren'Py Lint` e os 10 casos manuais (`QA-01` a `QA-10`, em PT-BR e JA) passaram sem bugs bloqueadores
- **WHEN** o criador registra os ajustes encontrados no playtest interno
- **THEN** o **Gate 3A** DEVE ser marcado como concluído em `tasks.md`, liberando a etapa de Polimento da Demo Pública M1 (Fase 4B) ou o planejamento do Arco 1
