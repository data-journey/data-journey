# Game Development Lifecycle, Stage Gates & Anti-Patterns

Use this 6-stage studio lifecycle to steer any game from raw idea to release with predictable momentum and minimal rework.

```text
1. Concept (High Concept) -> 2. Pre-Production (Living GDD + Risk Prototype) -> 3. Vertical Slice
                                                                                       |
6. Launch & Live Ops <- 5. Polish & QA (Playtesting) <- 4. Production (Alpha -> Beta)
```

---

## Stage 1 — Concept & Ideation (Prerequisites Before Full GDD)
**Goal:** Validate *what* the game is, *who* plays it, *why* it stands out, and *whether* the team can realistically build it—on one page.

**Required Outputs:**
1. **Player Fantasy & One-Sentence Pitch** (setting + core verb + unique hook).
2. **Target Audience, Session Length & Primary Platform** (e.g., PC-first, web, mobile; offline vs online).
3. **3 Design Pillars** (tiebreaker rules).
4. **Feasibility & Risk Register** (team size, art/audio pipeline, #1 technical risk, #1 fun/scope risk).
5. **Initial MoSCoW Scope** for the first playable milestone.

**Exit Criteria (Gate 1 -> Stage 2):**
- Pitch, pillars, audience, platform, and realistic constraints are explicitly approved by the creator.
- Major technical/art risks have concrete mitigations (e.g., placeholders first, pure-language simulators instead of heavy external runtimes).

**Studio Anti-Pattern to Avoid:** *The Worldbuilding Trap* — writing 40 pages of lore, 12 characters, and Act 3 endings before proving the first 10 minutes are fun.

---

## Stage 2 — Pre-Production (Living GDD + Technical Proof)
**Goal:** Flesh out the modular **Living GDD** for the first milestone and prove the riskiest mechanic works inside the target engine using placeholders.

**Required Outputs:**
- Micro/Macro Core Loop and MDA alignment.
- Focused Cast/World/Level sheet **only for the Vertical Slice**.
- Engine installed, modular project skeleton created, and state persistence (Save/Load) verified.
- Greybox/placeholder prototype of the riskiest mechanic running end-to-end.

**Exit Criteria (Gate 2 -> Stage 3):**
- Engine builds and runs locally with zero setup blockers.
- The riskiest interactive mechanic works end-to-end with automated tests or manual verification.
- Vertical Slice `Must Have` list is frozen.

**Studio Anti-Pattern to Avoid:** *Infinite Engine Refactoring* — building generic frameworks for Level 20 mechanics before Level 0 is playable.

---

## Stage 3 — Vertical Slice (First Complete Playable Slice)
**Goal:** Ship **one small, complete slice** (e.g., a 10–15 min prologue, one level, one full run) with every core system wired together—using placeholders where final art isn't ready.

**Exit Criteria (Gate 3 -> Stage 4):**
- Playable start-to-finish with menus, Save/Load, failure recovery, and progression working.
- At least one full playtest completed; pacing, clarity, and fun bottlenecks logged and fixed.
- Repeatable production pipeline proven (adding Slice #2 requires content/data, not rewriting the engine).

**Studio Anti-Pattern to Avoid:** *Art Before Fun* — commissioning or polishing dozens of final assets before playtesting the slice and discovering a screen layout or mechanic needs to change.

---

## Stage 4 — Production (Content Assembly: Alpha -> Beta)
**Goal:** Scale content using the proven Vertical Slice pipeline while gradually replacing placeholders with final art, UI, and audio.

- **Alpha (Feature Complete):** All gameplay mechanics/engines exist and function; art/writing may still be draft or placeholder.
- **Beta (Content Complete):** All levels/chapters, story arcs, and final assets are integrated; **feature freeze** starts—only bugfixes, tuning, and polish allowed.

**Studio Anti-Pattern to Avoid:** *Late Feature Creep* — adding brand-new mechanics during Beta instead of polishing what exists.

---

## Stage 5 — Polish & QA (Playtesting -> Gold Master)
**Goal:** Eliminate friction, soft-locks, typos, pacing drags, and platform bugs through structured testing with fresh players.

### Studio Playtest Protocol (Crucial for Narrative & Educational Games)
1. Recruit 2–5 testers matching the target audience who have **zero prior context**.
2. **Do not explain or rescue them** while they play—watch silently and take notes.
3. Log every moment where they: hesitate > 10 seconds, misread UI, skip walls of text, miss a joke, or fail a challenge for unclear reasons.
4. Fix the game/UI/onboarding—never blame the player.

**Exit Criteria (Gate 5 -> Stage 6):**
- Zero blocker/crash bugs, clean engine lint/checks, verified Save/Load & rollback.
- Packaged build tested on a clean machine/folder outside the dev environment.

---

## Stage 6 — Launch & Post-Launch
**Goal:** Publish on the chosen platform (e.g., itch.io for fast indie validation/demos, Steam for broader PC release), monitor player feedback, ship hotfix patches, and optionally plan episodic arcs or expansions.
