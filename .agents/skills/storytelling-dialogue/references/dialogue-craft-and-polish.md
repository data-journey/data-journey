# Dialogue Craft, Staging Patterns & Anti-AI-Slop Polish Guide

Practical reference for writing vivid, immersive Visual Novel and narrative game scenes.

---

## 1. Before / After Rewrites (What "Immersive" Actually Looks Like)

### Example A — Opening Hook (Exposition Dump vs. Sensory *In Media Res*)
- **Weak (Flat / Robotic):**
  > "Welcome to the startup office. I am very nervous because I want to be a data intern here. I love their game very much, even though I don't know how to program yet."
- **Strong (Immersive / Active):**
  > *O ar-condicionado da recepção parece regulado para congelar servidores — ou candidatos nervosos.*
  > *Na parede, um pôster de três metros do Dragão Estelar brilha logo acima da minha carteira de trabalho quase em branco.*
  > `MC:` "Respira. Você decorou todas as taxas de banner desse jogo. Quão diferente pode ser 'Engenharia de Dados'?"
  > *(Spoiler: muito diferente.)*

### Example B — *Tsundere* / Sarcastic Mentor (On-the-Nose vs. Subtext + Action)
- **Weak (Telling instead of Showing):**
  > `Mentor:` "You did a good job solving the logic test. Even though I teased you earlier, I am secretly impressed and want you to succeed."
- **Strong (Subtext + Visual Beat):**
  > *(Ela confere a tela verde duas vezes, como se procurasse um bug escondido.)*
  > `[sprite: neutral -> blush]`
  > `Mentor:` "...Espera. Você não quebrou nada?"
  > *(Um silêncio de dois segundos. Ela ajeita o fone no pescoço e desvia o olhar pro monitor.)*
  > `Mentor:` "Hmph. Sorte de principiante. Mas... chega às nove amanhã. E traz um caderno decente."

### Example C — Comedic Timing (*Boke -> Beat -> Tsukkomi*)
- **Weak (Over-explained joke):**
  > `A:` "We should just give all players 10 free pulls so they stop leaving the game, that would be really easy!"
  > `B:` "No, that is a bad idea because it would ruin the in-game economy and cost the company too much money."
- **Strong (*Boke* + Beat + *Tsukkomi*):**
  > `MC (sincero):` "Ué, esse gráfico de queda é fácil de arrumar — é só dar dez giros grátis pra todo mundo!"
  > *(Silêncio absoluto na sala. Até o barulho da cafeteira parece parar.)*
  > `[sprite: smug]`
  > `Mentor:` "...Maravilhoso. E você vai passar o seu cartão de crédito pra pagar o servidor quando a economia do jogo evaporar, gênio?"

---

## 2. Character Voice Card Template

Fill one quick card per recurring character inside the project's narrative spec:

```markdown
### Voice Card: [Character Name]
- **Speech Speed / Length:** [e.g., Short, razor-sharp sentences / Rapid-fire run-ons]
- **Signature Tone:** [e.g., Dry corporate sarcasm masking quiet pride]
- **Go-to Metaphors:** [e.g., Architecture/performance vs. RPG/gacha/coffee]
- **When Flustered:** [e.g., Clears throat, nitpicks an unrelated detail, hides behind a screen]
- **Never Says:** [e.g., Never gives overly cheesy compliments; never speaks like a textbook]
```

---

## 3. Visual Novel Staging & Pacing Techniques (Engine-Friendly)

When writing for Visual Novels (such as Ren'Py), treat text display as an actor's breath:
- **Micro-pauses for comic or emotional timing:**
  - `"...Sério mesmo?{w=0.4} Você colocou o ELSE em primeiro lugar?"`
- **Sudden interruptions (overlapping energy):**
  - `MC:` `"Eu posso explicar, é que na hora—{nw}"`
  - `Ally:` `[vpunch]` `"ELE SALVOU A ESPADA LENDÁRIA! MEXE NA CÂMERA!"`
- **Speed shifts for whispers, panic, or deadpan:**
  - Slow dread/embarrassment: `"{cps=18}...Eu não disse que você foi ruim.{/cps}"`
  - Hyper-energetic rant: `"{cps=65}Relaxa-que-eu-tenho-café-duplo-e-um-script-que-quase-nunca-pega-fogo!{/cps}"`
- **Expression-Before-Text Sync:** Switch sprites *slightly before* or *right on* the emotional turn so the player's eye catches the blush/shock as the punchline lands.
- **Voice Clip Pairing (Partial JP Voice Style):** Pair key emotional lines with short 1–2s voice reactions (`hmph`, `eh`, `wait`, `nice`, `sigh`) rather than silent monotony.

---

## 4. Mandatory Anti-AI-Slop Dialogue Checklist

Audit every finished scene before moving on:
- [ ] **Covered Nameplate Test:** Cover all character names—can you tell who speaks every line?
- [ ] **Kill Robotic Openers:** Remove generic fillers (*"Com certeza!"*, *"Excelente pergunta!"*, *"Veja bem, na verdade..."*, *"É importante lembrar que..."*).
- [ ] **Cut the "Explanation After the Joke":** End comedic lines right on the punch word; delete any trailing sentence that explains why it was funny.
- [ ] **Textbox Brevity:** No spoken dialogue box exceeds ~2–3 short lines on screen.
- [ ] **Action/Sensory Anchors:** Every scene has at least 1–2 concrete sensory or physical micro-actions (a mug thudding, keyboard clatter, adjusting headphones, avoiding eye contact).
- [ ] **Natural Spoken Rhythm:** Uses natural spoken contractions and cadence in the script's native language (e.g., natural PT-BR like *"tá"*, *"pra"*, *"ué"*, *"calma aí"* where appropriate for casual characters vs. cleaner phrasing for formal ones).
- [ ] **Choice Payoff:** Every dialogue choice produces an immediate, noticeably different reaction before the scene flows forward.
