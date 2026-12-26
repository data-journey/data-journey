# Playtest Log — Demo Pública M1 (Capítulo 0: "Nunca Venda Seu SSR!")

> **Spec de referência:** `openspec/changes/bootstrap-chapter-0-prototype/specs/ch00-m1-demo-release/spec.md`
> **Regra de condução:** observar **sem intervir nem explicar comandos** durante a sessão. Registrar apenas fatos observados, tempos e citações anonimizadas.

---

## Critérios de Aprovação do *Fun Risk* (Gate 3B)
Cortes fixados antes da 1ª sessão, para 5 pessoas. São uma proposta do Game Design Review de 2026-12-25; **falta o criador confirmar**.

- [ ] **Conclusão:** 4 de 5 terminam o Capítulo 0 sem desistir
- [ ] **Duração:** mediana entre 15 e 25 min, com o trio de desafios em até 12 min
- [ ] **Humor:** 3 de 5 riem ou reagem bem a pelo menos 1 cena de Yara/Lia, sem ninguém perguntar
- [ ] **Gancho:** 3 de 5 respondem "sim" ao Capítulo 1
- [ ] **Compreensão:** 3 de 5 acertam pelo menos 2 das 3 perguntas de compreensão (6a, 6b, 6c)
- [ ] **Clareza:** mediana ≥ 4 em cada desafio
- [ ] **Clima:** no máximo 1 de 5 diz que o notebook quebrou a história

Com menos de 5 pessoas, o resultado é indício, não aprovação.

---

## Kit do Facilitador

**Quem recrutar:** 5 pessoas (mínimo 2) que nunca programaram (nem planilha com fórmula avançada), de preferência que joguem ou gostem de anime. Quem já viu o jogo ou o roteiro não conta. Anote se a pessoa conhece jogos gacha: isso separa trava de vocabulário de trava de lógica.

**Antes:**
1. Abra o projeto pelo Ren'Py Launcher. O log de tempo só existe em modo desenvolvedor, nunca no build empacotado.
2. Faça 1 ensaio completo com alguém do projeto e confira se o arquivo apareceu em `playtest-logs/`.
3. A cada pessoa, no Launcher: **Apagar dados persistentes**. Sem isso, o treino e os pontos de quem jogou antes passam para a próxima.
4. Preferências no padrão, **Novo Jogo**. O build ainda não tem áudio: avise. Peça licença para anotar.
5. Jogue numa sessão só: fechar e carregar um save interrompe o log de tempo.
6. Diga só: "Jogue como se estivesse em casa e fale o que pensar. Não vou ajudar, mas nada do que você fizer está errado."

**Durante:** não explique nem aponte. Anote travas de mais de 10 s, risos, frases ditas e o que a pessoa tentou clicar. Se pedir ajuda: "O que você faria se eu não estivesse aqui?". Anote à mão quanto tempo passa entre fechar o Cartão de Missão e o 1º clique em Testar (alvo: menos de 30 s). Encerre se a pessoa quiser parar e registre onde foi.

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


---

## Sessões Registradas

| Testador | Perfil (Zero-Exp / Estudante / Dev) | Build (Alpha Placeholders / MVP Arte) | Concluiu? | Tempo Total | Tempo D1 / D2 / D3 | Rank Final (`S/A/B`) | Dicas D1 / D2 / D3 | Quer jogar Cap. 1? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P01 | — | — | — | — | — | — | — | — |
| P02 | — | — | — | — | — | — | — | — |
| P03 | — | — | — | — | — | — | — | — |

---

## Diário de Fricções & Reações

### P01 *(preencher após sessão)*
- **Onde travou ou hesitou (> 10s):**
- **Onde riu ou comentou positivamente:**
- **Entendeu sem explicação externa: `IF / ELIF / ELSE` e `rarity`? O laço e o total? O que um teste prova?**
- **Bugs ou incômodos visuais/áudio:**
- **Ação corretiva decidida antes do *script freeze*:**

---

## Decisão de *Script Freeze*
- **Status:** Pendente de playtest cego (2–5 iniciantes)
- **Data do freeze:** *(preencher após aplicar ajustes das sessões)*
- **Próximo passo pós-freeze:** tradução EN/JA de `game/chapters/ch00_prologue.rpy` + clipes curtos de voz JP (VOICEVOX) + build empacotado via `python tools/build_bundle.py`.
