# Delta Spec: Menu "Desafios" (modo treino)

## ADDED Requirements

### Requirement: Acesso pelo menu principal
- O menu principal DEVE ter o botão "Desafios", que abre `dj_training_menu` (modal, sobre o menu).
- A lista mostra, por desafio: título, "com <mentora>", melhor Rank de treino (ou "—"), pontos ganhos "+n/+2" e "Jogar ▶".
- Antes de terminar o Prólogo, os botões "Jogar" ficam desativados com o aviso "Termine o Prólogo para liberar os desafios de treino.".
- No treino, o cabeçalho do desafio mostra "Sair do treino ✕" (sai sem gravar).

### Requirement: Pontos de treino sem farm
- O resultado do treino DEVE ser gravado em `persistent.dj_training_mastery` por `apply_challenge_mastery` (melhor Rank, nunca rebaixa; teto B=+1, A/S=+2; limite do Rank S vale também no treino). **Só os 2 extras pagam pontos** (`TRAINING_PAID_CHALLENGE_IDS`, 2026-12-26); os 3 desafios da história guardam só o melhor Rank e mostram "—" no lugar dos pontos.
- Os pontos vão para a mentora do desafio (`definition.mentor_id`).
- **Aprovado pelo criador em 2026-12-25 (`G3A-D4` de `fix-ch00-gate-3a`):** um save só recebe pontos de treino depois de terminar o Prólogo. Novo Jogo começa com afinidade 0 com Yara e Lia, preservando o equilíbrio de `GAP-D1`; os pontos pendentes entram ao fim do Prólogo e depois a cada load.
- Cada save que já passou do Prólogo DEVE receber, a cada load, só a diferença entre o que o treino ganhou e o que aquele save já recebeu (`training_delivered`). Total por desafio e por save ≤ +2, qualquer que seja o número de repetições.
- O toast mostra "Treino: Yara +2 ♪".

### Requirement: Conteúdo do treino
- Os 3 desafios do Cap. 0 entram agora (`TRAINING_CHALLENGE_IDS`).
- Mais 2 extras de revisão (só no treino), aprovados pelo criador em 2026-12-23, sobre a mochila do evento (6 itens, 2 SR):
  - **Faxina Pré-Evento** (`extra_event_filter`, Yara, filtro `IF/ELIF/ELSE`): o evento precisa de SR como material, então SSR → `LOCK_SSR`, SR → `KEEP`, R e C → `SELL`. O rascunho é o filtro de ontem com 2 linhas a mudar: `in ("R", "SR") → KEEP` e `else → KEEP`. Ensina: quando o pedido muda, a regra muda junto.
  - **Quanto Vale o Estoque SR?** (`extra_sr_stock`, Lia, laço `for`): `sr_stock_value` soma `sell_gold` só dos SR (900 + 700 = 1600). O rascunho vem com `== "C"` (do desafio 2) e `return` dentro do laço (1º teste: `RETURN_INSIDE_LOOP`). Erros novos: `SUMS_SOLD_ITEMS` (somou os C) e `SUMS_NON_SR_ITEMS` (`!= "SSR"` deixou C e R entrarem).
  - Os dois têm 3 dicas, passo a passo da Lia, Rank S limitado a 5 testes reprovados e `awards_affinity=False` (só pagam pelo treino).
- **Exceção de currículo:** desafio que só aparece no menu Desafios PODE revisar um conceito já ensinado, com uma variação (twist). Desafio da história continua com 1 conceito novo.
- Teto total do treino: Yara +2 (Faxina), Lia +2 (Estoque SR).
