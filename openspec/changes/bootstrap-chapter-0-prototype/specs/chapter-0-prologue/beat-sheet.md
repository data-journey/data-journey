# Ficha de Design (4 Batidas): Capítulo 0 — "Nunca Venda Seu SSR!"

> **Arco:** Arco 0 — Algoritmos e Lógica | **Duração Alvo:** ~10–12 minutos  
> **Elenco Presente:** Protagonista (nome editável, padrão `Ren`), **Yara** (Tech Lead de Dados), **Lia** (Dev Python / Backend)  
> **Conceito Ensinado (1 foco único):** **Algoritmo** = `Entrada (Dados)` -> `Regras de Decisão (IF / ELIF / ELSE)` -> `Saída (Ação)`  
> **Contexto da Startup:** Dia de Open House / Seleção de Estágio na **PixelNeko Studios** (*Starlight Chronicles*)

---

## Batida 1 — Perrengue Cômico / Gancho *In Media Res* (2–3 min)

* **Cenário:** `bg pixelneko_lobby` (Recepção cheia de pôsteres gigantes de *Starlight Chronicles* e estátua de gato pixelado) -> `bg pixelneko_data_room` (Sala do time de dados cheia de monitores e canecas de café).
* **Abertura rápida (< 2 min):**
  1. O jogador escolhe o **nome do protagonista** (padrão: `Ren`).
  2. Ele chega suando frio ao **Open House / Seleção de Estágio de Dados** da *PixelNeko Studios*. Ele é top 1% em *Starlight Chronicles* — sabe de cor todas as taxas de banner e lore das personagens —, mas **nunca abriu um editor de código na vida**.
  3. **A Gafe:** Enquanto admira um monitor com um gráfico de quedas de jogadores, ele solta em voz alta: *"Nossa, esse gráfico parece fácil de arrumar — é só dar 10 giros grátis pra todo mundo!"*
  4. **Entrada da Yara** (`yara smug`, rabo de cavalo alto, fone no pescoço, jaqueta estilosa de startup): *"Interessante... E quem exatamente vai pagar a conta do servidor quando a economia de gemas colapsar, fã nº 1?"*
  5. Ela pega o currículo praticamente em branco do protagonista, dá um sorrisinho sarcástico e esnoba: *"Sem Python, sem SQL, sem estágio prévio... Você veio pra vaga de Engenharia de Dados ou pro campeonato de cosplay?"*
  6. **Entrada da Lia** (`lia excited` com `hop` + `vpunch`, mecha colorida, camisa xadrez, notebook cheio de adesivos): *"Ei, pega leve com o garoto, Yara! Pelo menos ele sabe jogar o nosso jogo — metade dos candidatos ontem chamou o Dragão Estelar de 'lagarto azul'!"*
* **Micro-Escolha 1 (Primeira Afinidade + Reação Imediata):**
  * **Opção A:** *"Eu não sei programar ainda, mas aprendo rápido — me testa agora!"* -> `Yara +2` (ela arqueia a sobrancelha, disfarça um sorriso orgulhoso/corado: *"Hmph... coragem você tem. Vamos ver se aguenta 5 minutos."*)
  * **Opção B:** *"Valeu por me salvar, Lia! A propósito, o Dragão Estelar é claramente de elemento Luz."* -> `Lia +2` (Lia explode de rir e dá um soco amigável no ombro dele; Yara revira os olhos com um leve ciúme cômico)
  * **Opção C:** *"Na verdade... posso começar servindo café enquanto aprendo?"* -> `Yara +1`, `Lia +1` (Yara: *"Nossa máquina de espresso é mais cara que seu celular, nem encosta."*)
* **O Incidente que dispara o Teste Relâmpago:**
  * Um alerta pisca na tela da Lia: um patch novo de *Starlight Chronicles* adicionou o botão **"Limpar Mochila Automática"** e os jogadores estão em pânico no fórum porque têm medo de vender itens **SSR** por acidente!
  * **Yara** joga um notebook no colo do protagonista: *"Quer provar que consegue pensar como alguém de Dados? Esquece código por hoje. Se você conseguir montar a **lógica** certa desse filtro sem destruir o inventário de nenhum jogador, eu aprovo você pra próxima fase."*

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

* **Todos os 5 itens verdes (`PASS`):**
  * **Lia** comemora exageradamente (`lia excited` + `hop`): *"PASSOU DE PRIMEIRA — ou quase! A mochila dos jogadores está salva!"*
  * **Reação dinâmica da Yara** (varia conforme desempenho!):
    * *Passou sem usar Dica Nível 3 (ou em até 2 tentativas):* `Yara +2`. Ela cruza os braços, olha pro lado levemente corada (`yara blush`): *"Hmph... Nada mal para quem chegou sem saber o que era um algoritmo. Só não deixa isso subir à cabeça."*
    * *Usou todas as dicas, mas persistiu até acertar:* `Yara +1`, `Lia +1`. Yara: *"Você não desistiu quando quebrou — e em Engenharia de Dados, sobreviver ao primeiro bug já te coloca na frente de metade dos candidatos."*
* **Recompensa & Progressão:**
  * Yara entrega um crachá temporário de visitante/pré-selecionado: *"Parabéns, [player_name]. Você sobreviveu ao filtro de lógica. Amanhã às 9h eu quero ver você transformar essas mesmas regras em **Python de verdade**."*
  * Lia sussurra pro protagonista antes de fechar a cena (`lia grin`): *"Relaxa, eu levo café duplo amanhã pra te ensinar Python antes da Yara chegar — se ela descobrir minhas gambiarras, eu nego até a morte!"*
  * **Cargo atualizado:** `Aspirante Zero` -> `Pré-Selecionado (Lógica Aprovada)`.
* **Gancho final:** Tela de encerramento do Prólogo com resumo da afinidade (`Yara`, `Lia`), conceito salvo no Caderno do Estagiário e prévia: **"Próximo Episódio — Capítulo 1: Café, Gambiarras e Seu Primeiro Script Python!"**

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
