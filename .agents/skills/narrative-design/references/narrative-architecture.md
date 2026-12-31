# Narrative Architecture, Agency Audits & Ren'Py 8.x Story Systems

Reference guide for structuring engaging interactive episodes, balanced choices, emotional arcs, and Ren'Py 8.x narrative tooling.

---

## 1. Episode Agency & Pacing Blueprint (10–15 Min Episode)

| Minute | Narrative Beat | Interaction / Choice Type | Protagonist Role |
| :--- | :--- | :--- | :--- |
| **0–2 min** | Cold Open + Sensory Arrival | **Choice 1 — Flavor / Expression** (sets 1 callback flag) | Establishes personality & goal immediately |
| **2–4 min** | Inciting Mishap + Cast Chemistry | **Choice 2 — Social / Affinity** (equal total point budget) | Active banter participant (pushes back, jokes, takes stance) |
| **4–6 min** | Crisis Escalation + Framing | **Choice 3 — Instinct / Foreshadowing** (previews the mechanic) | Thinks out loud about the real problem before the tutorial |
| **6–10 min** | Visual Guide + Core Gameplay | Interactive panels + hands-on challenge | Solves the problem directly |
| **10–12 min** | Dynamic Payoff + Social Close | **Choice 4 — Closing Social Beat** (companion A / B / group) | Reaps emotional reward, plants character-arc seed, hooks next episode |

---

## 2. Choice Math & Anti-Inflation Guardrails

- **Symmetric Point Budget Rule:** If Option A grants `CharA +2` and Option B grants `CharB +2`, a balanced Group Option C should grant `CharA +1, CharB +1` (total = `2` across all branches). Never let one option silently grant more total points than the others.
- **No Unintended Cross-System Exploits:** Keep challenge/mastery affinity strictly inside the centralized anti-farm progression service—never award extra manual affinity points in an `else:` failure/low-rank dialogue branch.
- **Callback Economy:** One lightweight boolean/string flag per chapter (`default chXX_flag = "..."`) that triggers 1–2 custom lines later creates huge illusion of reactivity at near-zero maintenance cost.

---

## 3. Character Emotional Arc Progression (Ranks 0–5)

| Bond Rank | Emotional Stage | What Changes in Story |
| :--- | :--- | :--- |
| **Rank 0** | First Impression / Armor Up | Public persona, comedic friction, testing the protagonist |
| **Rank 1** | Icebreaker | First small crack in the armor; playful banter unlocks |
| **Rank 2** | Shared Crisis Partner | Trust under pressure; admits a minor flaw or worry |
| **Rank 3** | Quiet Confidant | Shares origin of their personal conflict/fear |
| **Rank 4** | Emotional Turning Point | Vulnerability acknowledged; unmistakable romantic/partnership tension |
| **Rank 5** | Full Partnership (*SSR Bond*) | Conquers conflict together; eligible for Closing Route Ending |

---

## 4. Official Ren'Py 8.x Narrative Systems Integration

Based on official Ren'Py 8.x documentation (`https://www.renpy.org/doc/html/`):

- **Dialogue History (`config.history_length`):** Always explicitly set `define config.history_length = 250` in `options.rpy` (raw Ren'Py defaults to `None`, silently disabling `_history_list`!). Render `h.who` and `h.what` with `substitute False` in `screen history` to prevent double interpolation.
- **Automatic Voice Pipeline (`config.auto_voice`):** Configure `define config.auto_voice = "audio/voice/{id}.ogg"` early. After **script freeze**, use Launcher -> **Extract Dialogue** (`dialogue.tab`) to get stable line IDs for full voice acting without cluttering scripts with manual `voice` lines. Use `voice sustain` when a reaction clip or ambient chatter should carry smoothly across consecutive lines.
- **Character Callbacks (`Character(..., callback=...)`):** Attach lightweight callbacks listening to `"show_done"` and `"slow_done"` events (checking `if not interact: return`) for subtle typewriter text blips or expressive audio cues.
- **Text Interpolation vs. Text Tags:**
  - `[variable]` interpolates simple variables/attributes (never function calls `()` or arithmetic `+ 1` inside `[...]`; precompute into a variable first). Escape literal `[` as `[[` or use `substitute False`.
  - `{w=0.4}`, `{cps=24}...{/cps}`, `{nw}`, `{i}...{/i}` control actor breath, comedic pauses, and overlapping interruptions.
- **Modular Expressions via `layeredimage`:** For production art (Stage 4), define characters with `layeredimage` (`always` base body + mutually exclusive `group outfit` / `group face` + conditional `group blush when (...)`) so scripts simply write `show yara blush` or `show yara casual happy` without exploding sprite file counts.

---

## 5. Pre-Freeze Narrative Design Audit Checklist

- [ ] **Agency Density:** At least 3–4 choices per 10–12 min episode (never > 3 minutes without player input)? A project spec may set a higher count; use it (Data Journey: 5–7 speech choices per episode).
- [ ] **Protagonist Presence:** Does `mc` speak actively (~25–35% of dialogue lines) with distinct personality?
- [ ] **Balanced Math:** Do all branches of each affinity choice share a fair point budget with zero exploits?
- [ ] **Callback Payoff:** Does every choice trigger immediate 1–3 line distinct reactions (and ideally 1 later callback)?
- [ ] **Closing Hook & Replayability:** Does the episode end with a compelling social choice + teaser for the next episode?
- [ ] **History & Checkpoint Hygiene:** `config.history_length` enabled, `renpy.checkpoint()` after every modal screen, and `default` declared for every chapter flag?
