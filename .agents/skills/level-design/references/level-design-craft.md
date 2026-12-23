# Level Design Craft, Flow Balancing & Anti-Exploit Audit Guide

Practical frameworks for designing levels, puzzles, educational challenges, and boss/capstone encounters.

---

## 1. Kishotenketsu Applied to Interactive Challenges

| Phase | Purpose | Design Rule | Common Mistake |
| :--- | :--- | :--- | :--- |
| **Ki (Setup)** | Make the problem visible and personal | Show a broken starter state or live crisis before any rules wall | Starting with a blank editor and a 3-paragraph spec |
| **Sho (Practice)** | Build confidence with immediate feedback | Every click/test produces instant row-by-row or step-by-step visual output | Opaque "Failed 2/5 tests" with no indication of *which* case broke |
| **Ten (Twist)** | Trigger the "Aha!" moment | Introduce one sharp edge case (order precedence, `NULL`, `429`, data skew) | Stacking 3 unrelated twists in the same level |
| **Ketsu (Payoff)** | Lock in mastery and motivation | Reward clean execution with narrative reaction + Mastery Rank + next-level hook | Abruptly returning to menu without letting the player savor progress |

---

## 2. Diagnostic Failure Design (Never "Wrong, Try Again")

For every challenge, enumerate the **exact failure taxonomy** in priority order before writing validation code:
1. **Structural / Input Errors:** empty submission, malformed block, invalid order (e.g., fallback `ELSE` placed before specific conditions).
2. **Catastrophic Domain Failure (Comedic/Memorable):** the highest-stakes mistake in the scenario (e.g., selling a legendary item, dropping a table without `WHERE`, triggering a server meltdown).
3. **Incomplete Coverage:** cases that fell through with no rule/output.
4. **Precision Mismatch:** close solution with 1–2 edge cases wrong -> highlight the exact failing row/node.

Each error class must map to:
- A unique semantic `error_code` (constant, never magic string);
- Visual highlight on the exact offending item/row/line;
- In-character diagnostic hint pointing to the *cause*, not spoiling the entire answer on try #1.

---

## 3. Cognitive Load & Difficulty Curve Budgeting

- **Prologue / Level 0:** Zero typing friction if targeting absolute beginners; max 3–4 movable elements; 5 visible test cases covering happy path + 1 critical edge case.
- **Arc Progression (Episodes 1..N):**
  - Episode 1: Safe guided introduction of the new tool/syntax.
  - Episode 2: Realistic messy data / realistic constraint (dirty strings, duplicates, rate limits).
  - Episode 3 (Capstone / Boss): Integrate the new skill with **at least one previous arc's skill** under visible stakes (e.g., Server Health Meter).
- **Session Target:** 10–20 minutes per episode so players finish in one sitting with a clear victory beat.

---

## 4. Anti-Exploit & Fairness Audit Checklist

Audit every challenge and reward loop against these 5 exploits:
- [ ] **No Fail-Then-Replay Profit:** Failing with Tier 3 hints + replaying for Rank S must **never** yield more total reward than passing Rank S on the first try.
- [ ] **No Infinite Farm:** Replaying a completed level can upgrade displayed Mastery Rank (`B -> A -> S`) and pay only the unpaid reward difference—never grant full rewards again.
- [ ] **No Reset-Hint Laundering:** Resetting a puzzle draft must **never** reset `max_hint_tier` used in that attempt.
- [ ] **No Stale-Pass Cheating (`_dirty` guard):** Editing rules/code *after* passing must immediately disable the "Complete" button until tests pass again.
- [ ] **No Modal State Wipe / Soft-Lock:** Opening a codex/glossary or overlay panel mid-challenge must preserve the draft and never leak a `Return` action into the underlying challenge screen.

---

## 5. Pre-Implementation Level Design Review Checklist

- [ ] **Single Focus:** Does this level teach/test one clear primary concept (or explicitly serve as an integration capstone)?
- [ ] **Instant Affordance:** Does the starter state immediately show *what is broken* on the first click?
- [ ] **Side-by-Side Clarity:** Can the player see inputs, live test output, and mentor feedback without losing context?
- [ ] **3-Tier Safety Net:** Do Tier 1 (concept), Tier 2 (scaffold), and Tier 3 (blueprint) smoothly rescue stuck beginners?
- [ ] **Accessibility Verified:** Color + explicit icon/text (`✓ PASS` / `✗ FAIL`), keyboard ergonomics (`Enter`), and reduced-motion support?
- [ ] **Playtest Target Logged:** Target completion time and friction watchpoints documented for the Playtest Log?
