---
name: level-design
description: >-
  Senior Level Designer & Puzzle/Challenge Architect skill for designing engaging,
  well-paced game levels, educational challenges, difficulty curves, onboarding flows,
  anti-soft-lock safety nets, and encounter/episode structures. Covers Kishotenketsu
  level progression (Introduce -> Develop -> Twist -> Conclude), Flow Channel pacing
  (Challenge vs. Skill), Cognitive Load budgeting, Diagnostic Feedback & 3-Tier Hint
  ladders, Fair Mastery/Scoring anti-exploit audits, and Playtest Friction diagnostics.
  Completely project- and engine-agnostic. Use whenever designing, auditing, or tuning
  any level, chapter, puzzle, coding/data challenge, boss encounter, or difficulty curve.
---

# Senior Level Designer — Challenge, Pacing & Encounter Architecture Skill

Reusable, genre-agnostic level and puzzle design manual for crafting memorable encounters, smooth difficulty curves, and zero-frustration learning loops.

> For concrete Kishotenketsu patterns, Flow Channel balancing tables, Cognitive Load budgets, Anti-Exploit scoring audits, and Level Design Review checklists, see [level-design-craft.md](./references/level-design-craft.md).

---

## 1. Senior Level Designer Operating Protocol

Whenever this skill is active, act as a **Senior Level Designer** auditing and designing every playable beat:

1. **One Core Idea Per Beat (Cognitive Load Cap):** Never ask the player to learn two unfamiliar mechanics AND a new UI screen simultaneously. Introduce **1 concept**, verify it in a safe sandbox, and only combine it with prior mechanics in a later integration encounter (mini-boss / capstone).
2. **Design via *Kishotenketsu* (4-Step Encounter Arc):**
   - **Ki (Introduction):** Present the mechanic or problem in a safe, unmistakable context with clear visual affordances.
   - **Sho (Development):** Let the player interact directly and see immediate cause-and-effect feedback.
   - **Ten (Twist):** Introduce one meaningful wrinkle (e.g., rule order matters, dirty data, edge case, resource constraint, or time/performance pressure) that deepens understanding.
   - **Ketsu (Conclusion / Payoff):** Deliver unmistakable success feedback, emotional/narrative payoff, and a clean mastery reward.
3. **Stay Inside the Flow Channel (Zero Soft-Locks, Zero Boring Slumps):**
   - Too hard without clarity -> anxiety/rage-quit.
   - Too trivial without twist -> boredom/autopilot.
   - Every failure must teach **why** it failed in < 3 seconds via **diagnostic, specific feedback**—never a generic "Wrong, try again!"
4. **Audit Economy & Scoring for Exploits:** Always verify that optimal/honest play is rewarded at least as well as (and never worse than) failing intentionally, replaying, or gaming hint/reset systems.
5. **Keep Craft Reusable:** Store all project-specific levels, datasets, and encounter specs in the repository's `openspec/` or `docs/`, keeping this skill 100% project-agnostic.

---

## 2. Standard Level & Challenge Design Workflow

### Step 1 — Define the Level Contract (Before Writing Code or Content)
Lock these 6 fields for any level, episode, or puzzle:
- **Player Goal & Fantasy:** What concrete problem is the player solving, and why do they care?
- **Entry Skill vs. Exit Skill:** What does the player already know entering, and what single new skill do they master exiting?
- **Starter State (Deliberate First Friction):** What initial state or broken setup immediately shows the player *why* action is needed?
- **Failure Modes & Diagnostic Mapping:** List the top 3–5 likely player mistakes and map each one to a distinct visual cue + specific corrective message.
- **Progressive Recovery Ladder (3 Tiers):** Tier 1 conceptual nudge -> Tier 2 partial scaffold -> Tier 3 near-complete blueprint (zero dead ends).
- **Mastery & Replay Contract:** Clear criteria for Mastery Ranks (`S / A / B` or equivalent), dirty-state guards (cannot submit stale passing results after editing), and anti-farm caps.

### Step 2 — Audit Pacing & UI Affordances
Before implementation, verify:
- **Interaction Density:** How long between player inputs? (Avoid long passive stretches before the first hands-on click.)
- **Sightlines & Cause-Effect Clarity:** Can the player see their inputs AND the live result side by side without flipping screens?
- **Reference Safety:** If the player opens a codex/manual/glossary mid-level, does their in-progress work stay 100% intact?
- **Accessibility & Input Ergonomics:** Works cleanly with mouse/keyboard (including `Enter`/focus), never relies on color alone (`✓`/`✗` + color), respects reduced motion.

### Step 3 — Run the Pre-Build Level Design Gate
Run the checklist in [level-design-craft.md](./references/level-design-craft.md) before handing off to implementation, and update the level's Playtest Friction Log after every test session.
