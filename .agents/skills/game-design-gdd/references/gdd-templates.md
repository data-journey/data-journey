# Universal GDD, Cast, Chapter, Risk & Playtest Templates

Adapt any template below to the project's genre, tone, and documentation layout (`openspec/` or `docs/`).

---

## 1. One-Page Living GDD (Stage 1 & 2)

```markdown
# [Game Title] — Game Design Document (GDD)
> **Status:** Living Document | **Stage:** [1–6] | **Genre:** [...] | **Engine:** [...] | **Platform:** [...]

## 1. Executive Pitch
- **One-Sentence Pitch:** [Who the player is, what they do, what makes it unique, and the hook.]
- **Player Fantasy:** ["I started as..., experienced..., and ended up feeling..."]
- **Target Audience & Session Length:** [e.g., 10–20 min episodes / 15 min runs]

## 2. Design Pillars (Tiebreakers)
1. **[Pillar 1]:** [Short rule used to resolve design debates.]
2. **[Pillar 2]:** [...]
3. **[Pillar 3]:** [...]

## 3. Core Loop
- **Micro Loop:** `[Action]` -> `[Challenge / State Change]` -> `[Feedback / Reward]` -> `[Repeat]`
- **Macro Loop:** `[Session Goal]` -> `[Progression / Unlocks]` -> `[Higher Stakes / New Content]`

## 4. MDA Framework
- **Mechanics (Rules):** [Core inputs, stats, progression, win/recovery conditions.]
- **Dynamics (Emergent Play):** [Expected player habits, experimentation, trade-offs.]
- **Aesthetics (Target Feelings):** [e.g., Discovery, Comedy, Fellowship, Mastery, Tension.]

## 5. Risk & Feasibility Register
| Risk Area | Risk Description | Severity | Concrete Mitigation |
| :--- | :--- | :--- | :--- |
| Technical | [e.g., Running X offline across OSes] | High | [e.g., Pure-Python simulator / sandbox] |
| Art / Audio | [e.g., Solo dev without drawing background] | High | [e.g., Placeholders first -> VRoid/Krita/licensed packs] |
| Scope | [e.g., Too many chapters/systems at once] | High | [e.g., Strict Vertical Slice + MoSCoW] |

## 6. Scope Matrix (MoSCoW) — Current Milestone
| Feature / System | Priority | Status | Notes / Assumptions |
| :--- | :--- | :--- | :--- |
| ... | **Must Have** | Planned | Vertical Slice requirement |
| ... | **Should Have** | Planned | Adds polish if time permits |
| ... | **Could Have** | Idea | Nice-to-have |
| ... | **Won't Have** | Deferred | Explicitly out of scope for this milestone |

## 7. Decision Log
- **[YYYY-MM-DD]:** [Key decision and rationale.]
```

---

## 2. Character / Cast Sheet (Narrative, VN, RPG, Adventure)

```markdown
### [Character Name]
- **Role in World / Gameplay:** [Mentor, Rival, Ally, Party Member, Shopkeeper, Boss, etc.]
- **Personality & Core Dynamic:** [Traits, flaws, contrast with other cast members, relationship arc.]
- **Gameplay Function:** [What mechanic, route, tutorial, or reward system they own.]
- **Voice & Visual Direction:**
  - Speech style / catchphrases / quirks: [...]
  - Silhouette, palette, outfit, signature props: [...]
  - Required MVP art states: [e.g., neutral, happy, smug, blush, shock, explaining]
- **Progression / Affinity Triggers:** [What player choices or performance unlock bonus reactions/scenes.]
```

---

## 3. Level / Chapter / Encounter Design Sheet (4-Beat Structure)

```markdown
## [Level / Chapter ID] — [Title]
- **Core Objective:** [What the player achieves or learns.]
- **New Mechanic / Concept Introduced:** [1 primary focus.]
- **Cast Present:** [Lead + supporting contrast character(s).]
- **Pacing Beats:**
  1. **Hook / Setup (2–3 min):** [Active situation, stakes, mood, first micro-choice.]
  2. **Safe Introduction (2–3 min):** [Analogy/visual demo in 3–5 short screens; unlock codex entry.]
  3. **Core Challenge / Twist (3–6 min):** [Hands-on task, inputs, pass criteria, failure feedback & 3-tier hints.]
  4. **Payoff & Transition (2 min):** [Character reaction, reward/affinity, hook to next chapter.]
- **Assets Needed (Placeholders First):** [Backgrounds, sprites, diagrams/UI, BGM/SFX.]
```

---

## 4. Game Design Review Checklist (Pre-Implementation Gate)

Before coding any milestone or chapter, audit every item:
- [ ] **Pillar Alignment:** Every `Must Have` feature serves at least one Design Pillar.
- [ ] **Core Loop Closure:** Player actions give crisp feedback and feed back into progression.
- [ ] **MDA Consistency:** Mechanics genuinely produce the target emotional aesthetic.
- [ ] **Cast & Pacing Check:** Opening hooks within 2 minutes; max 1–2 major characters in prologue; no >5-screen exposition walls.
- [ ] **No Dead Ends (Flow):** Failure states give friendly in-character feedback and smooth recovery (hints/retries).
- [ ] **Platform & Packaging Check:** Chosen libraries/assets match target platforms (PC/Web/Mobile).
- [ ] **Vertical Slice Discipline:** Non-essential features are explicitly deferred in MoSCoW.
- [ ] **Doc-Sync:** Living specs/GDD, Decision Log, and `tasks.md` match approved decisions.

---

## 5. Playtest Observation Log (Stages 3 & 5)

```markdown
## Playtest Session — [YYYY-MM-DD] | Tester: [Profile] | Build: [Version]
- **Completion Time:** [X min]
- **Where they smiled / engaged most:** [...]
- **Confusion / Friction Points (>10s hesitation or misunderstanding):**
  1. [Scene/Screen] -> [What happened] -> [Actionable fix]
- **Difficulty & Hints Used:** [Which challenge, how many tries, which hint tier helped]
- **Top 3 Fixes Before Next Milestone:**
  1. [...]
  2. [...]
  3. [...]
```
