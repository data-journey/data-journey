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

O criador DEVE executar e aprovar todos os 7 cenários manuais abaixo no **Ren'Py Launcher (`Executar Projeto`)**:

| # | Caso de Teste Manual | Comportamento Obrigatório Esperado |
| :--- | :--- | :--- |
| **QA-01** | **Crachá de Nome (Bordas & Teclado)** | Testar campo vazio / só espaços (vira `"Ren"`), texto > 16 caracteres (trunca em 16) e confirmação tanto pelo botão quanto pela tecla **`Enter`** (`K_RETURN`/`K_KP_ENTER`). |
| **QA-02** | **Erros Diagnósticos no Desafio** | (a) Rodar regras iniciais `[C→SELL, R→KEEP, ELSE→SELL]` → `SSR_SOLD` com Yara `shock` + shake visual (e `Moonlight Bow (SR)` também em `FAIL`, forçando descobrir `rarity in ("R", "SR")`); (b) Mover `ELSE` para o topo → `ELSE_BEFORE_IF` com Yara `smug`; (c) Remover cobertura de `"C"` → `UNMATCHED_ITEM` com Lia `panic`. |
| **QA-03** | **Trava `_dirty`, Rótulo de Dica & Anti-Vazamento** | Passar 5/5 (habilita `Concluir ✓`) → alterar uma regra sem retestar (`Concluir ✓` DEVE desabilitar imediatamente). Testar dicas 1 → 2 → 3 confirmando aviso explícito de `Rank B` antes do Nível 3, retrato sincronizado (Lia 1/3, Yara 2), reset preservando `max_hint_tier` e Caderno sem vazar a solução literal. |
| **QA-04** | **Caderno + Rever Painéis no Desafio & no Replay** | Editar regras no `laptop_challenge` → abrir `[Caderno]` → abrir **`Rever Painéis`** na Aba 1 (`manga_panel` overlay `zorder 130`) e fechar → fechar Caderno → confirmar rascunho intacto e desafio aberto. Repetir abrindo `[Caderno]` **dentro de um Replay (`zorder 115`)** confirmando que o Caderno (`zorder 120`) abre **na frente** sem soft-lock. |
| **QA-05** | **Save/Load em 3 Pontos Críticos** | Salvar, fechar o jogo e recarregar: (1) antes da Escolha 1, (2) logo após desbloquear o Caderno, (3) logo após concluir o desafio. Verificar que nome, afinidade, cargo, `known_mentors` e `challenge_mastery` carregam intactos. |
| **QA-06** | **Rollback Pós-Modais & Anti-Farm** | Usar `Voltar` / `Scroll Up` após `manga_panel` e após `laptop_challenge` sem crash nem duplicação de afinidade. Em seguida, rejogar `ch00_backpack_filter` pelo Caderno fora do desafio e confirmar que o teto de afinidade (`+2` máx.) nunca é ultrapassado e o `affinity_toast` (`zorder 140`) aparece acima quando há diferença `+1`. |
| **QA-07** | **Acessibilidade, Ritmo & Troca de Idioma UI** | Ativar *"Reduzir Movimento"* (confirmar ausência de `vpunch` e shake), desativar *"Toast de Afinidade"*, alternar idioma PT-BR ↔ EN confirmando atualização de dicas/slides/UI, verificar coluna `Esperado` + rótulos `✓ PASS` / `✗ FAIL` e medir tempo alvo de playtest (**10–15 min** total; **2–5 min** na Batida 3). |

#### Scenario: Aprovação oficial do Gate 3A (Vertical Slice Jogável)
- **GIVEN** que `unittest`, `Ren'Py Lint` e os 7 casos manuais (`QA-01` a `QA-07`) passaram sem bugs bloqueadores
- **WHEN** o criador registra os ajustes encontrados no playtest interno
- **THEN** o **Gate 3A** DEVE ser marcado como concluído em `tasks.md`, liberando a etapa de Polimento da Demo Pública M1 (Fase 4B) ou o planejamento do Arco 1
