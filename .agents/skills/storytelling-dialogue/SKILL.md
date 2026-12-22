---
name: storytelling-dialogue
description: >-
  Senior Narrative Director & Dialogue Writer skill for crafting immersive, expressive,
  character-driven game scripts (Visual Novels, RPGs, adventure, slice-of-life, comedy/romance).
  Covers Character Voice Bibles (Covered Nameplate Test), Subtext (Iceberg Rule), anime comedic
  timing (Boke/Tsukkomi & The Beat), sensory scene staging, concise textbox pacing, interactive
  interruptions, and a mandatory Anti-AI-Slop Dialogue Polish Pass. Completely project- and
  engine-agnostic. Use whenever writing, rewriting, or reviewing game dialogue, character banter,
  romantic/comedic beats, or tutorial conversations.
---

# Senior Narrative Director — Storytelling & Dialogue Craft Skill

A reusable, project-agnostic writing manual for turning flat, robotic exposition into living, memorable, anime/Visual-Novel-grade dialogue.

> For concrete Before/After rewrites, Boke/Tsukkomi timing structures, VN text-pacing tags (`{w}`, `{cps}`, `{nw}`), and the Anti-AI-Slop Revision Checklist, see [dialogue-craft-and-polish.md](./references/dialogue-craft-and-polish.md).

---

## 1. The 5 Laws of Immersive Game Dialogue

### Law 1 — The Covered Nameplate Test (Distinct Character Voice)
If you hide the character's name above the dialogue box, the player must still recognize who is speaking within **1 sentence**.
Give every recurring character a **Voice Card** before writing scenes:
- **Cadence & Sentence Length:** clipped/sarcastic vs. run-on/energetic vs. hesitant/overthinking.
- **Lexical Signature:** favorite metaphors, technical slang, verbal tics, or pet phrases (used sparingly so they feel natural, not cartoonish).
- **Emotional Armor:** how they deflect vulnerability (humor, nitpicking, changing the subject, pretending to be busy).

### Law 2 — The Iceberg Rule (Subtext Over Direct Confession)
Characters rarely announce their real emotions out loud. Put the **true feeling underneath the words**, and reveal it through **contrast with action/expression**:
- **Weak (On-the-nose):** *"I'm actually impressed by you and I like you, even though I act cold."*
- **Strong (Subtext + Staging):** `[sprite: blush -> looks away, adjusts headphones]` *"Hmph. For someone who didn't know what a variable was ten minutes ago... I guess you didn't completely embarrass me."*

### Law 3 — Comedic Timing (*Boke / Tsukkomi* + The Beat)
Great slice-of-life/anime comedy relies on rhythm, not random jokes:
1. **The *Boke* (Absurd/Sincere Setup):** Delivered with total deadpan sincerity (never winking at the camera).
2. **The Beat (Pause / Visual Hold):** A micro-silence, sprite stare, or sensory detail (`"..."` or a short narration line) that lets the absurdity hang in the air.
3. **The *Tsukkomi* (Sharp Reality Snap):** A fast, punchy comeback synced with a sprite swap (`shock`/`smug`) or screen punch (`vpunch`/`hpunch`/`hop`).

### Law 4 — Stage the Scene Like a Director (Textboxes Are Not Novel Paragraphs)
- **Textbox Budget:** Keep spoken lines to **1–3 punchy sentences max** per click. Split long thoughts into breathing beats with sprite/expression shifts in between.
- **Sensory Anchors:** Open every new location with 1–2 concrete sensory details (acoustics, temperature, smell of coffee, glow of monitors) instead of generic room descriptions.
- **Conflict Over Exposition:** Never write *"As you know, Bob..."* lore dumps. Smuggle explanations and tutorial concepts inside teasing, emergencies, or disagreements between characters.
- **Interruptions & Overlapping Energy:** Use sudden cut-offs (`—`), speed shifts, and mid-sentence interruptions to make banter feel alive.

### Law 5 — Mandatory Anti-AI-Slop Polish Pass
Never ship a first draft. Before finalizing any scene, run the **Dialogue Polish Pass** in [dialogue-craft-and-polish.md](./references/dialogue-craft-and-polish.md):
- Cut throat-clearing filler (*"Well, actually..."*, *"Let me explain..."*, *"That is a great question!"*).
- Replace generic politeness with character-specific reactions.
- Check that **every choice** earns an immediate, distinct 1–2 line payoff before reconverging.
- Read every line mentally aloud in the target language to ensure spoken cadence (natural contractions, colloquial rhythm, zero stiff literal translation).

---

## 2. Scene Writing Workflow (4 Steps)

1. **Set the Scene Core (Before Line 1):**
   - *Goal:* What does each character want in this scene? (Conflict = two wants colliding.)
   - *Emotional Arc:* What emotion does the scene start on -> end on? (e.g., *Nervous awe -> Humiliation -> Defiant spark -> Warm surprise*).
   - *Sensory Anchor:* 1–2 concrete details grounding the room.
2. **Draft Ugly & Honest (Subtext Extraction):**
   - Sketch what characters *really* mean first, then rewrite those lines into banter, deflection, and action beats.
3. **Stage Expressions, Pauses & Audio Cues:**
   - Mark sprite changes, physical micro-beats (`hop`, `vpunch`, pauses), and short voice-clip triggers right alongside the dialogue so text and visuals land together.
4. **Run the Polish Pass:**
   - Apply the Covered Nameplate Test, trim any textbox over 3 lines, sharpen punchlines (cut the extra sentence that over-explains the joke!), and verify smooth handoff into gameplay/choices.
