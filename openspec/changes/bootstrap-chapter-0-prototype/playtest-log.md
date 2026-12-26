# Playtest Log — Demo Pública M1 (Capítulo 0: "Nunca Venda Seu SSR!")

> **Spec de referência:** `openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-m1-demo-release/spec.md`
> **Regra de condução:** observar **sem intervir nem explicar comandos** durante a sessão. Registrar apenas fatos observados, tempos e citações anonimizadas.

---

## Critérios de Aprovação do *Fun Risk* (Gate 3B)
- [ ] **Taxa de conclusão:** ≥ 80% concluem o Capítulo 0 sem desistir
- [ ] **Duração alvo:** em torno de **~20 minutos** (com **até ~10 min** no trio de desafios do Notebook)
- [ ] **Engajamento / Humor:** risada ou reação positiva explícita em pelo menos 1 cena de Yara/Lia
- [ ] **Retenção / Gancho:** interesse explícito em jogar o Capítulo 1 ("Café, Gambiarras e Seu Primeiro Script Python")

---

## Kit do Facilitador

**Quem recrutar:** 2 a 5 pessoas que nunca programaram (nem planilha com fórmula avançada), de preferência que joguem ou gostem de anime. Quem já viu o jogo ou o roteiro não conta.

**Antes:**
1. Abra o projeto pelo Ren'Py Launcher. O log de tempo só existe em modo desenvolvedor, nunca no build empacotado.
2. Preferências no padrão, som ligado, **Novo Jogo**. Peça licença para anotar.
3. Diga só: "Jogue como se estivesse em casa e fale o que pensar. Não vou ajudar, mas nada do que você fizer está errado."

**Durante:** não explique nem aponte. Anote travas de mais de 10 s, risos, frases ditas e o que a pessoa tentou clicar. Se pedir ajuda: "O que você faria se eu não estivesse aqui?". Encerre se a pessoa quiser parar e registre onde foi.

**Depois:**
1. Copie os tempos de `playtest-logs/sessao-<data>-<hora>.md`: batidas, desafios, maior dica e testes reprovados. Desafio abandonado aparece como "não concluído".
2. Faça as perguntas abaixo antes de comentar o jogo.

| # | Pergunta | Resposta |
| :--- | :--- | :--- |
| 1 | De 1 a 5, quanto você se divertiu? Em que momento mais? | aberta |
| 2 | Em que momento quis parar ou pular? | aberta |
| 3 | O que o `ELSE` faz? E por que o total começa antes do laço? | certo / quase / não |
| 4 | De 1 a 5, quão claro estava o que fazer em cada desafio? | nota por desafio |
| 5 | Como você descreveria a Yara e a Lia para um amigo? | aberta |
| 6 | Jogaria o Capítulo 1 hoje? Por quê? | sim / talvez / não |

---

## Sessões Registradas

| Testador | Perfil (Zero-Exp / Estudante / Dev) | Build (Alpha Placeholders / MVP Arte) | Concluiu? | Tempo Total | Tempo no Desafio | Rank Final (`S/A/B`) | Dicas Usadas | Quer jogar Cap. 1? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P01 | — | — | — | — | — | — | — | — |
| P02 | — | — | — | — | — | — | — | — |
| P03 | — | — | — | — | — | — | — | — |

---

## Diário de Fricções & Reações

### P01 *(preencher após sessão)*
- **Onde travou ou hesitou (> 10s):**
- **Onde riu ou comentou positivamente:**
- **Entendeu o papel de `IF / ELIF / ELSE` e `rarity` sem explicação externa?**
- **Bugs ou incômodos visuais/áudio:**
- **Ação corretiva decidida antes do *script freeze*:**

---

## Decisão de *Script Freeze*
- **Status:** Pendente de playtest cego (2–5 iniciantes)
- **Data do freeze:** *(preencher após aplicar ajustes das sessões)*
- **Próximo passo pós-freeze:** tradução EN/JA de `game/chapters/ch00_prologue.rpy` + clipes curtos de voz JP (VOICEVOX) + build empacotado via `python tools/build_bundle.py`.
