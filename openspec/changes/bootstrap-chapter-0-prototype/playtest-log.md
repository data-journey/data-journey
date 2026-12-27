# Playtest Log — Demo Pública M1 (Capítulo 0: "Nunca Venda Seu SSR!")

> **Spec de referência:** `openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-m1-demo-release/spec.md`
> **Regra de condução:** observar **sem intervir nem explicar comandos** durante a sessão. Registrar apenas fatos observados, tempos e citações anonimizadas.

---

## Critérios de Aprovação do *Fun Risk* (Gate 3B)
Cortes fixados antes da 1ª sessão, para 5 pessoas. Propostos no Game Design Review de 2026-12-25 e adotados em 2026-12-26, quando o criador autorizou aplicar as recomendações. Esta lista é a **fonte única**: `gate.md`, `game-concept` e o spec do M1 só apontam para cá.

- [ ] **Conclusão:** 4 de 5 terminam o Capítulo 0 sem desistir
- [ ] **Duração:** mediana entre 15 e 25 min, com o trio de desafios em até 12 min (soma dos 3 tempos de desafio do log, que incluem o Cartão de Missão; Guias Mangá e pontes ficam fora)
- [ ] **Humor:** 3 de 5 riem ou reagem bem a pelo menos 1 cena de Yara/Lia, sem ninguém perguntar
- [ ] **Gancho:** 3 de 5 respondem "sim" ao Capítulo 1
- [ ] **Compreensão:** 3 de 5 acertam pelo menos 2 das 3 perguntas de compreensão (6a, 6b, 6c)
- [ ] **Clareza:** mediana ≥ 4 em cada desafio
- [ ] **Clima:** no máximo 1 de 5 diz, na pergunta 2, que o notebook quebrou a história (perdeu o fio ou quis pular para voltar à cena)

Com menos de 5 pessoas, o resultado é indício, não aprovação.

---

## Kit do Facilitador

**Quem recrutar:** 5 pessoas (com 2 já dá para achar travas, mas não para aprovar) que nunca programaram (nem planilha com fórmula avançada), de preferência que joguem ou gostem de anime. Quem já viu o jogo ou o roteiro não conta. Anote se a pessoa conhece jogos gacha: isso separa trava de vocabulário de trava de lógica.

**Antes:**
1. Abra o projeto pelo Ren'Py Launcher. O log de tempo só existe em modo desenvolvedor, nunca no build empacotado.
2. Faça 1 ensaio completo com alguém do projeto e confira se o arquivo apareceu em `playtest-logs/`.
3. A cada pessoa, no Launcher: **Apagar dados persistentes**. Sem isso, o treino e os pontos de quem jogou antes passam para a próxima.
4. Preferências no padrão, **Novo Jogo**. O build tem efeitos e música provisória, mas ainda não tem vozes: avise e confira se o som do computador está ligado. Peça licença para anotar.
5. Prefira uma sessão só. Se a pessoa fechar e continuar depois, o log recomeça num arquivo novo em `playtest-logs/`: some os dois. O tempo entre o último evento do 1º arquivo e o fechamento não é contado.
6. Diga só: "Jogue como se estivesse em casa e fale o que pensar. Não vou ajudar, mas nada do que você fizer está errado."

**Durante:** não explique nem aponte. Anote travas de mais de 10 s, risos, frases ditas e o que a pessoa tentou clicar. Se pedir ajuda: "O que você faria se eu não estivesse aqui?". Anote à mão quanto tempo passa entre fechar o Cartão de Missão e o 1º clique em Testar (alvo: menos de 30 s). Encerre se a pessoa quiser parar e registre onde foi.

**A tela dos desafios (para anotar com os nomes certos):** arquivos do projeto à esquerda (só leitura), código no centro, terminal dos testes embaixo, enunciado e chat da mentora à direita. As linhas com ► abrem a lista de versões; ▲ ▼ mudam a ordem das regras (só no desafio 1). Print de referência: rode `python tools/ui_snapshots.py --language pt_br` e abra `21_desafio_1_pendente.png`.

| O que observar | Anote |
| :--- | :--- |
| Achou as linhas com ► sozinho? | tempo até o 1º clique |
| Desafio 1 abre com o `else` no meio: percebeu que a ordem importa? | sozinho / depois do teste / só com dica |
| Entendeu ▲ ▼ no desafio 1? | sim / tentou outra coisa |
| Tentou clicar nos arquivos da esquerda? | sim / não |
| Leu o terminal antes de mexer no código? | sim / não |
| Leu o chat da mentora depois do erro? | sim / não |

**Depois:**
1. Copie os tempos de `playtest-logs/sessao-<data>-<hora>.md`: batidas, desafios, maior dica e testes reprovados. Desafio abandonado aparece como "não concluído".
2. Faça as perguntas abaixo, nesta ordem, antes de comentar o jogo. O tempo de cada desafio no log inclui a leitura do Cartão de Missão.

| # | Pergunta | Resposta |
| :--- | :--- | :--- |
| 1 | Como foi jogar isso? Conta do seu jeito. Depois: de 1 a 5, que nota você dá? | aberta + nota |
| 2 | Quando a história parou e o notebook abriu, o que você sentiu? E na volta? | aberta |
| 3 | Teve algum momento em que sua atenção caiu? Qual? ("não" vale) | aberta |
| 4 | Como você descreveria a Yara e a Lia para um amigo? | aberta |
| 5 | De 1 a 5, quão fácil foi saber o que fazer em cada desafio? | nota por desafio |
| 6a | O que acontece com um item que não bate em nenhuma regra de cima? | certo / quase / não |
| 6b | Se o `total = 0` ficasse dentro do `for`, o que mudaria? | certo / quase / não |
| 6c | Um teste ficou verde. O que dá para concluir? | certo / quase / não |
| 7 | O capítulo acabou. O que você faria agora, se estivesse em casa? Só depois: jogaria o Capítulo 1? | sim / talvez / não |

**Gabarito da compreensão** (vale a ideia, não as palavras):

| # | Certo | Quase |
| :--- | :--- | :--- |
| 6a | Cai no `else` (o que sobra); sem `else`, fica sem ação | "Vai para a última regra", sem saber por quê |
| 6b | A soma zera a cada item e não acumula | "Dá errado", sem dizer que zera |
| 6c | Só que aquele caso funciona; precisa testar outros | "Que está certo, mas acho que tem que testar mais" |

"Reagiu bem" conta quando a pessoa ri, comenta a cena ou repete uma fala sem ninguém perguntar.

---

## Sessões Registradas

| Testador | Perfil (Zero-Exp / Estudante / Dev) | Build (Alpha Placeholders / MVP Arte) | Concluiu? | Tempo Total | Tempo D1 / D2 / D3 | Rank Final (`S/A/B`) | Dicas D1 / D2 / D3 | Quer jogar Cap. 1? | Nota geral (1–5) | Clareza D1 / D2 / D3 (1–5) | Compreensão 6a / 6b / 6c | Humor: riu ou reagiu bem? (cena) | Clima: o notebook quebrou a história? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P01 | — | — | — | — | — | — | — | — | — | — | — | — | — |
| P02 | — | — | — | — | — | — | — | — | — | — | — | — | — |
| P03 | — | — | — | — | — | — | — | — | — | — | — | — | — |
| P04 | — | — | — | — | — | — | — | — | — | — | — | — | — |
| P05 | — | — | — | — | — | — | — | — | — | — | — | — | — |

---

## Diário de Fricções & Reações

### P01 *(preencher após sessão)*
- **Respostas abertas (perguntas 1 a 4):**
- **Onde travou ou hesitou (> 10s):**
- **Onde riu ou comentou positivamente:**
- **Entendeu sem explicação externa: `IF / ELIF / ELSE` e `rarity`? O laço e o total? O que um teste prova?**
- **Bugs ou incômodos visuais/áudio:**
- **Ação corretiva decidida antes do *script freeze*:**

### P02 *(preencher após sessão)*
- **Respostas abertas (perguntas 1 a 4):**
- **Onde travou ou hesitou (> 10s):**
- **Onde riu ou comentou positivamente:**
- **Entendeu sem explicação externa: `IF / ELIF / ELSE` e `rarity`? O laço e o total? O que um teste prova?**
- **Bugs ou incômodos visuais/áudio:**
- **Ação corretiva decidida antes do *script freeze*:**

### P03 *(preencher após sessão)*
- **Respostas abertas (perguntas 1 a 4):**
- **Onde travou ou hesitou (> 10s):**
- **Onde riu ou comentou positivamente:**
- **Entendeu sem explicação externa: `IF / ELIF / ELSE` e `rarity`? O laço e o total? O que um teste prova?**
- **Bugs ou incômodos visuais/áudio:**
- **Ação corretiva decidida antes do *script freeze*:**

### P04 *(preencher após sessão)*
- **Respostas abertas (perguntas 1 a 4):**
- **Onde travou ou hesitou (> 10s):**
- **Onde riu ou comentou positivamente:**
- **Entendeu sem explicação externa: `IF / ELIF / ELSE` e `rarity`? O laço e o total? O que um teste prova?**
- **Bugs ou incômodos visuais/áudio:**
- **Ação corretiva decidida antes do *script freeze*:**

### P05 *(preencher após sessão)*
- **Respostas abertas (perguntas 1 a 4):**
- **Onde travou ou hesitou (> 10s):**
- **Onde riu ou comentou positivamente:**
- **Entendeu sem explicação externa: `IF / ELIF / ELSE` e `rarity`? O laço e o total? O que um teste prova?**
- **Bugs ou incômodos visuais/áudio:**
- **Ação corretiva decidida antes do *script freeze*:**

---

## Decisão de *Script Freeze*
- **Status:** Pendente de playtest cego (5 iniciantes)
- **Data do freeze:** *(preencher após aplicar ajustes das sessões)*
- **Próximo passo pós-freeze:** tradução EN/JA de `game/chapters/ch00_prologue.rpy` + clipes curtos de voz JP (VOICEVOX) + build empacotado via `python tools/build_bundle.py`.
