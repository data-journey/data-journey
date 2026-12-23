# Proposta: Correção dos Gaps da Sessão 1 (Capítulo 0)

## Por quê

A auditoria da Sessão 1 (Capítulo 0 jogável, mudança `bootstrap-chapter-0-prototype`) foi feita por três direções sêniores (UI/UX, Narrativa, Game Design) em 22/12/2026. O loop do capítulo fecha e todos os itens **Must** do MoSCoW existem, mas há bugs visíveis ao jogador, um exploit de Rank via rollback, quebras de Voice Card e desequilíbrio de afinidade que impedem o **Gate 3A** (tarefa 4.3 da mudança de bootstrap).

Esta mudança transforma cada achado em uma **issue independente**, com ID, critério de aceite e tarefa própria, para corrigir uma por vez sem misturar escopo.

## O que muda

- **Grupo A — Bloqueia playtest (técnico, sem decisão pendente):** issues `GAP-A1` a `GAP-A6`.
- **Grupo B — Sistema e consistência (técnico):** issues `GAP-B1` a `GAP-B8`.
- **Grupo C — Narrativa (reescritas de fala):** issues `GAP-C1` a `GAP-C6`.
- **Grupo D — Decisões de design do criador:** issues `GAP-D1` a `GAP-D5`. Ficam **bloqueadas** até o criador aprovar uma opção; a opção aprovada é registrada aqui e no spec afetado (Doc-Sync).
- **Grupo E — Polimento:** issues `GAP-E1` a `GAP-E5`.

Ordem recomendada: A → B → C → (D, conforme decisões) → E. Cada issue é um commit.

## Fora de escopo

- Tela "Capítulos" no Menu Principal (Should Have do marco do Cap. 1, já registrada em `ui-ux-wireframes`).
- Tradução completa EN/JA das falas do Cap. 0 e voz VOICEVOX (dependem do *script freeze*, tarefa 4.4).
- Arte definitiva, BGM e SFX (itens Should/Could do MoSCoW).
- Novos capítulos, motores ou mentoras.

## Capacidades impactadas

- **Nova (delta spec):** `ch00-gap-fixes` — requisitos verificáveis de cada issue.
- **Referências vivas que podem receber Doc-Sync:** `narrative-and-characters`, `progression-and-affinity`, `ui-ux-wireframes`, `game-concept`, e as specs da mudança `bootstrap-chapter-0-prototype` (`ch00-ui-screens`, `ch00-prologue-script`, `ch00-qa-gate`, `design.md`).
- **Depende de:** nenhuma outra mudança. **Desbloqueia:** tarefa 4.3 (QA Gate 3A) de `bootstrap-chapter-0-prototype`.
