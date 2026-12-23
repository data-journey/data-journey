---
name: narrative-design
description: >-
  Senior Narrative Designer & Story Systems Architect skill for Visual Novels, RPGs,
  and educational narrative games. Distinct from line-level dialogue polish
  (storytelling-dialogue), this skill owns macro story architecture: season/arc pacing,
  Trunk-and-Bond-Events routing, player agency density (meaningful choices every 1.5-2 min),
  choice taxonomies & callbacks, multi-rank character emotional arcs, mystery foreshadowing,
  narrative-gameplay cohesion, replayability, and Ren'Py 8.x narrative integration
  (Character callbacks, auto_voice/dialogue.tab, history, text pacing tags, layeredimage cues).
  Completely project-agnostic. Use whenever structuring chapters, arcs, choices, endings,
  character arcs, or auditing player agency and story pacing.
---

# Senior Narrative Designer — Story Architecture, Agency & Choice Systems Skill

Reusable, engine-friendly manual for designing **interactive** stories where the player feels like the active protagonist—not a passive reader clicking "Next" while NPCs talk to each other.

> For concrete Choice Taxonomies, Trunk-and-Bond-Events architecture, Protagonist Agency Audits, Emotional Arc Blueprints, and Ren'Py 8.x Narrative Integration patterns, see [narrative-architecture.md](./references/narrative-architecture.md).

---

## 1. Narrative Design vs. Dialogue Writing (Clear Boundary)
- **`narrative-design` (This Skill — The Architect):** Designs the *skeleton and interactive systems* of the story—arc structure, player agency frequency, choice consequences/callbacks, protagonist presence ratio, mystery beats, character emotional arcs across ranks, and narrative-to-gameplay handoffs.
- **`storytelling-dialogue` (Companion Skill — The Scriptwriter):** Crafts the *line-by-line voice*—Voice Cards, Boke/Tsukkomi timing, Iceberg subtext, sensory anchors, and the Anti-AI-Slop Polish Pass.

Use **both together**: design the interactive structure first with `narrative-design`, then script and polish the lines with `storytelling-dialogue`.

---

## 2. The 5 Laws of Interactive Narrative Design

### Law 1 — Player Agency Density (Never Make the Player a Spectator)
- In a 10–15 minute Visual Novel episode, place **3 to 4 meaningful choices** (roughly **1 decision every 1.5–2.5 minutes**).
- Keep the protagonist actively speaking, reacting, and pushing scenes forward (~25–35% of dialogue turns), never trapped silently while two NPCs carry the entire chapter.

### Law 2 — Balanced Choice Design (Zero Dominant Strategy)
Every choice must fall into one of 4 clear purposes:
1. **Expression / Flavor + Callback:** lets the player define the protagonist's personality and earns a witty callback later in the same chapter (zero point inflation).
2. **Social / Affinity Choice:** shifts relationship momentum (`+2` focused or `+1/+1` split—**always equal total point budget** across options so no option is mathematically "broken").
3. **Instinct / Narrative Foreshadowing Choice:** lets the player guess or weigh in on the upcoming gameplay problem before the tutorial/challenge opens.
4. **Closing Social / Replay Choice:** lets the player choose who to spend the chapter's final beat with, driving emotional payoff and replayability.

### Law 3 — Trunk-and-Bond Architecture (Scale Without Combinatorial Bloat)
- Keep the main campaign/curriculum on **one unified Trunk** so 100% of players experience every core plot beat and gameplay mechanic.
- Channel relationship/affinity points into **modular Bond Events (Ranks 1–5)**, subtle dialogue callbacks/jealousy beats, and **Closing Endings**—never multiply full-chapter branches exponentially.

### Law 4 — Narrative-Gameplay Cohesion (Story Fuels Mechanics; Mechanics Reveal Story)
- Every gameplay encounter must erupt directly from a concrete narrative crisis (never "now pause the story for Exercise 3").
- Every gameplay outcome (clean victory vs. messy recovery, mastery rank, discovered data anomaly) must trigger a distinct narrative reaction and advance the overarching campaign mystery.

### Law 5 — Multi-Rank Emotional Arcs (Humans Behind the Archetypes)
Give every recurring companion a **hidden human vulnerability** tied directly to their craft/role, revealed gradually:
- **Chapter 0 / Prologue:** Plant 1 subtle hairline crack in their armor (never dump their full backstory in Scene 1).
- **Ranks 1–3:** Escalate shared work moments, comedic friction, and quiet trust.
- **Ranks 4–5:** Resolve the personal conflict through partnership with the protagonist, culminating in the closing route payoff.

---

## 3. Standard Narrative Design Workflow

1. **Map the Episode Skeleton:** Target runtime, 4-beat curve, exact count & spacing of choices (3–4 per 10–12 min episode), and protagonist speaking ratio.
2. **Audit Choice Math & Payoffs:** Verify symmetric total point budgets, immediate 1–3 line reactions per option, and zero fail-then-replay exploits.
3. **Seed Overarching Threads:** Confirm at least 1 subtle mystery/campaign clue and 1 character-arc breadcrumb per episode.
4. **Sync with Engine Capabilities:** Plan `config.history_length`, `config.auto_voice` (`dialogue.tab` post-script-freeze), `Character(..., callback=...)` voice blips, `layeredimage` expression hooks, and safe `renpy.checkpoint()` boundaries.
5. **Run the Agency & Pacing Review** in [narrative-architecture.md](./references/narrative-architecture.md) before writing or freezing scripts.
