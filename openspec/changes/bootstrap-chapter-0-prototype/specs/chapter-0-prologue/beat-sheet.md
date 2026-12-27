# Ficha de Design (4 Batidas): Capítulo 0 — "Nunca Venda Seu SSR!"

> **Arco:** Arco 0 — Algoritmos e Lógica | **Duração Alvo:** ~20 minutos  
> **Elenco Presente:** Protagonista (nome editável, padrão `Ren`), **Yara** (Tech Lead de Dados), **Lia** (Dev Python / Backend)  
> **Conceito Ensinado (1 foco único):** **Algoritmo** = `Entrada (Dados)` -> `Regras de Decisão (IF / ELIF / ELSE)` -> `Saída (Ação)`  
> **Contexto da Startup:** Dia de Open House / Seleção de Estágio na **PixelNeko Studios** (*Starlight Chronicles*)

---

## Batida 1 — Perrengue Cômico / Gancho *In Media Res* (2–3 min)

* **Cenário:** `bg pixelneko_lobby` (Recepção cheia de pôsteres gigantes de *Starlight Chronicles* e estátua de gato pixelado) -> `bg pixelneko_data_room` (Sala do time de dados cheia de monitores e canecas de café).
* **Abertura rápida + Escolha 1 — Chegada no Lobby (< 2 min):**
  1. O jogador escolhe o **nome do protagonista** (padrão: `Ren`) no Crachá de Visitante.
  2. Ele chega suando frio ao **Open House / Seleção de Estágio de Dados** da *PixelNeko Studios*. **Escolha 1 (Quebra-gelo no Lobby — dá voz ao protagonista e gera callback na cena):** enquanto espera, decide entre *(A) admirar o pôster do Dragão Estelar*, *(B) espiar o telão de métricas ao vivo*, ou *(C) encarar a cafeteira futurista da recepção*.
  3. **A Gafe:** Ao analisar o gráfico de quedas no telão, solta em voz alta: *"Ué, esse gráfico aí é fácil de arrumar — é só dar dez giros grátis pra todo mundo!"*
  4. **Entrada da Yara** (`yara smug`, rabo de cavalo alto, fone no pescoço, jaqueta estilosa de startup): *"Maravilhoso. E você vai passar o seu cartão pra pagar o servidor quando a economia de gemas evaporar, fã nº 1?"*
  5. **Entrada da Lia** (`lia excited` com `hop` + `vpunch`, mecha colorida, camisa xadrez, notebook cheio de adesivos) + bate-bola de trio com o protagonista participando ativamente da discussão.
* **Escolha 2 — Reação à Esnobada da Yara e Defesa da Lia (Primeira Afinidade):**
  * **Opção A:** *"Não sei programar ainda, mas aprendo rápido — me testa agora!"* -> `Yara +2` (ela cora disfarçando, ajeita o fone e aceita o desafio)
  * **Opção B:** *"Valeu por me salvar, Lia! E o Dragão Estelar é claramente de elemento Luz."* -> `Lia +2` (Lia explode de rir; Yara solta um ciúme cômico seco)
  * **Opção C:** *"Olha... posso começar servindo café enquanto aprendo?"* -> `Yara +1`, `Lia +1` (Yara: *"Nossa máquina de espresso custa mais que o seu celular, nem chega perto."*)
* **O Incidente + Escolha 3 — Pergunta-Pegadinha na Sala de Dados (Aquecimento Pré-Desafio):**
  * Alerta no fórum: o patch novo liberou **"Limpar Mochila Automática"** e os jogadores temem vender **SSR** por acidente.
  * Antes de abrir os painéis do Guia Mangá, **Yara** testa o instinto lógico do protagonista com uma pergunta rápida (*"Se você só pudesse garantir UMA coisa na regra número um do filtro, qual seria?"* — **0 pontos de afinidade**, puramente narrativa para manter simetria exata `Yara máx. 5` / `Lia máx. 5` conforme GAP-D1):
    * *Trancar os SSR primeiro* -> Yara aprova o instinto de priorizar o risco mais caro;
    * *Vender lixo Comum primeiro* -> gancho cômico antecipando o rascunho inicial, que vende primeiro;
    * *Colocar 5 pop-ups de "Tem certeza?"* -> Lia ri do caos; Yara suspira sobre queda de retenção.

---

## Batida 2 — Explicação Estilo *Guia Mangá* (3–4 telas curtas)

**Regra de Pacing:** Máximo 4 painéis curtos com humor entre Lia (analogias caóticas) e Yara (precisão técnica).

1. **Painel 1 (`manga_ch00_p1_input`):** *O que é um Algoritmo?*  
   * **Analogia:** Receita de miojo / receita de poção no RPG — computador não "adivinha" intenção, ele só segue passos exatos na ordem em que você manda.
   * **Diagrama:** `[ITEM DA MOCHILA (Entrada)]` -> `[REGRAS (Processamento)]` -> `[AÇÃO (Saída)]`.
2. **Painel 2 (`manga_ch00_p2_if_else`):** *A Encruzilhada do `IF / ELSE` (SE / SENÃO)*  
   * **Yara:** *"Cada item chega com uma etiqueta chamada `rarity` (raridade): `C` (Comum), `R` (Raro), `SR` (Super Raro) ou `SSR` (Lendário)."*
   * **Diagrama:** Fluxograma estilo quadrinho de um guarda-costas na porta da mochila checando a etiqueta `rarity`.
3. **Painel 3 (`manga_ch00_p3_order`):** *A Pegadinha da Ordem das Regras!*  
   * **Lia** conta a gafe clássica dela: colocou *"tudo vai pro lixo"* antes de checar *"é SSR?"* e quase apagou a espada lendária do CEO!
   * **Moral visual:** A ordem importa! E o `ELSE` ("senão / resto") pega tudo o que sobrou no final.
4. **Painel 4 (`manga_ch00_p4_spec`):** *O Contrato do Teste da PixelNeko*  
   * Regra exata que o filtro precisa cumprir para todos os itens:
     * `rarity == "SSR"` -> `"LOCK_SSR"` *(Trancar para nunca vender!)*
     * `rarity == "SR"` ou `rarity == "R"` -> `"KEEP"` *(Guardar na mochila)*
     * Qualquer outro (`C` / `ELSE`) -> `"SELL"` *(Vender automaticamente)*
* **Desbloqueio Automático:** Salva a entrada `"algo_if_else"` (**Algoritmos: Entrada -> IF/ELSE -> Saída**) no **Caderno do Estagiário**, acessível a qualquer momento durante o desafio!

---

## Batida 3 — Desafio Prático no "Notebook do Estagiário" (3–5 min)

> **Roteiro que vale:** falas, dicas e erros estão em `game/engines/screenplay/chapter_00.py` e `game/chapters/ch00_prologue.rpy`. As falas abaixo são o rascunho de concepção.

### Mecânica Visual (Zero Digitação de Código no Cap. 0)
A tela `laptop_challenge` mostra:
1. **Esquerda:** 3 blocos/slots de regra clicáveis que o jogador configura escolhendo condição (`rarity == "SSR"`, `rarity == "SR"`, `rarity == "R"`, `rarity == "C"`, `rarity in ("R", "SR")`, `ELSE`) e ação (`"LOCK_SSR"`, `"KEEP"`, `"SELL"`), podendo também **reordenar** as regras (para sentir na prática por que a ordem importa!).
2. **Direita:** Prévia em tempo real dos **5 itens de teste da mochila de *Starlight Chronicles*** rodando pelas regras do jogador ao clicar em **"Testar Regras"**:

| Item (`item_name`) | `rarity` | Saída Esperada |
| :--- | :--- | :--- |
| `Broken Wooden Stick` | `"C"` | `"SELL"` |
| `Slime Jelly` | `"C"` | `"SELL"` |
| `Silver Knight Shield` | `"R"` | `"KEEP"` |
| `Moonlight Bow` | `"SR"` | `"KEEP"` |
| `Astral Dragon Blade` | `"SSR"` | `"LOCK_SSR"` |

*(Obs.: no painel, os nomes de campos/tokens técnicos `rarity`, `"SELL"`, `"KEEP"`, `"LOCK_SSR"` ficam sempre em Inglês simples em PT-BR/EN/JA, enquanto rótulos da UI e feedback mudam conforme o idioma ativo!)*

### Feedback Cômico em Tempo Real + Dicas Progressivas (3 Níveis)
* **Erro Crítico — Vendeu o `SSR`!** (`yara shock` + `vpunch`): *"VOCÊ VENDEU A ASTRAL DRAGON BLADE?! O suporte vai receber 40 mil tickets em 3 segundos!"*
* **Erro — Guardou item `C` ou vendeu `R`/`SR`:** (`lia panic`): *"Quase lá! Checa a linha vermelha na tabela à direita — algum item caiu na ação errada."*
* **Erro — Ordem invertida (`ELSE` antes das outras regras):** (`yara smug`): *"Se você colocar o `ELSE` no topo, ele engole tudo antes mesmo de checar o resto. Tenta pensar de cima pra baixo."*
* **Botão "Pedir Dica" (3 Níveis Progressivos — nunca trava o jogador):**
  * **Nível 1 (Lia — Dica Conceitual):** *"Começa protegendo o mais precioso no topo! Primeiro verifica se `rarity == 'SSR'`, depois cuida dos intermediários (`R` e `SR`), e deixa o resto pro `ELSE` no final."*
  * **Nível 2 (Yara — Estrutura Parcial):** *"Regra 1: `IF rarity == "SSR"` -> `"LOCK_SSR"`. Agora decide o que fazer na Regra 2 para `"R"` e `"SR"`, e o que fica no `ELSE` da Regra 3."*
  * **Nível 3 (Lia — Guia Quase Pronto):** Mostra exatamente as 3 regras na ordem certa (`IF rarity == "SSR" -> "LOCK_SSR"` | `ELIF rarity in ("R", "SR") -> "KEEP"` | `ELSE -> "SELL"`), faltando apenas o jogador aplicar e clicar em **Testar Regras**!

---

## Batida 4 — Recompensa, Comédia/Romance & Gancho para o Capítulo 1 (2 min)

> **Roteiro que vale:** falas, dicas e erros estão em `game/engines/screenplay/chapter_00.py` e `game/chapters/ch00_prologue.rpy`. As falas abaixo são o rascunho de concepção.

* **Todos os 5 itens verdes (`PASS`):**
  * **Lia** comemora exageradamente (`lia excited` + `hop`): *"PASSOU DE PRIMEIRA — ou quase! A mochila dos jogadores está salva!"*
  * **Reação dinâmica da Yara** (varia conforme desempenho!):
    * *Passou com Rank S ou A (sem Dica Nível 3):* `+2` distribuídos via `record_challenge_completion` (`Yara +1 / Lia +1`). Ela cruza os braços, olha pro lado levemente corada (`yara blush`); em Rank S concede reconhecimento exclusivo + **`★ SELO SSR`** no Caderno.
    * *Passou com Rank B (usou Dica Nível 3):* `+1` via `record_challenge_completion` (`Yara +1`, com `+1` restante para `Lia` ao melhorar no replay — teto `+2`, zero exploit). Yara: *"Quebrou, pediu ajuda, consertou. Metade dos candidatos para no 'quebrou'."*
* **Escolha da Lia (antes do desafio 3, 0 pts):** responder se o bug dela "fica entre a gente" (cúmplice / curioso / acolhedor), com retorno depois do desafio.
* **Recompensa, Promoção & Escolha 4 — Cena Social de Encerramento (2–3 min, Fator Replay!):**
  * Yara entrega o crachá de pré-selecionado (`Pré-Selecionado (Lógica Aprovada)`) e marca o teste de Python para amanhã às 9h.
  * **Escolha 4 (Quem abordar antes de ir embora? — cada opção concede +2 pts totais balanceados):**
    * **Ficar 2 minutos com a Yara** (`Yara +2`): mini-cena *tsundere* perto da saída plantando a primeira pista sutil da armadura emocional dela (já viu código sem teste quebrar produção; valoriza que ele testou antes de entregar).
    * **Tomar um café rápido com a Lia** (`Lia +2`): mini-cena energética/humana mostrando a admiração (e leve síndrome do impostor) dela pela Yara + promessa do café duplo pra ensinar Python.
    * **Ficar com as duas provocando uma à outra** (`Yara +1`, `Lia +1`): comédia de trio equilibrada fechando o dia com risada.
* **Gancho final:** Tela modal dedicada de encerramento da Demo (`chapter_end_card` em `zorder 105`) com Yara e Lia, resumo ao vivo (Cargo, Maestria, vínculos + Bond Event 1 desbloqueado), prévia **"Próximo Episódio — Capítulo 1: Café, Gambiarras e Seu Primeiro Script Python!"** e ações diretas (*Rejogar por Rank S*, *Abrir Caderno*, *Salvar Progresso* e *Voltar ao Menu Principal*).

---

## Assets Necessários no Capítulo 0 (Placeholders Padronizados Primeiro)

* **Cenários (`1920x1080`):**
  * `backgrounds/pixelneko_lobby.png`
  * `backgrounds/pixelneko_data_room.png`
* **Sprites (`yara_*` e `lia_*`):**
  * Yara: `neutral`, `smug`, `blush`, `shock`, `explaining`, `happy`
  * Lia: `neutral`, `excited`, `grin`, `panic`, `explaining`
* **Painéis Guia Mangá:**
  * `manga_panels/ch00_p1_input.png`
  * `manga_panels/ch00_p2_if_else.png`
  * `manga_panels/ch00_p3_order.png`
  * `manga_panels/ch00_p4_spec.png`
* **Áudio (Should Have — pós-MVP jogável):**
  * BGM leve *slice-of-life* de escritório + BGM tensa/cômica pro desafio
  * SFX de notificação/alerta, clique, acerto e erro cômico
  * Clipes curtos de voz JP para Yara e Lia (via VOICEVOX no protótipo)
