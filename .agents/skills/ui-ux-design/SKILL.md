---
name: ui-ux-design
description: >-
  Senior UI/UX Designer & Visual Systems Architect skill for Visual Novels,
  manga-editorial interfaces, and interactive educational games (optimized for Ren'Py 8.x
  Screen Language and GUI styling). Covers Design Systems & Color Tokens, Visual Hierarchy
  & Contrast (WCAG AA+), Dual-Mode Editorial vs. Workspace/IDE theming, 9-Slice Frame
  scaling, Style inheritance & state prefixes (idle/hover/selected/insensitive), Layout
  stability & spacing grids, ATL micro-interactions with reduced-motion accessibility,
  zorder & modal overlay architecture, keyboard/mouse ergonomics, and Ren'Py native
  accessibility (alt property & Self-Voicing). Completely project-agnostic. Use whenever
  designing, styling, auditing, or polishing game UI screens, HUDs, menus, codexes, or
  interactive mini-game workspaces.
---

# Senior UI/UX Designer — Visual Systems, Ergonomics & Ren'Py Styling Skill

Reusable, craft-focused manual for turning functional game screens into cohesive, expressive, accessible, studio-grade interfaces.

> For Ren'Py 8.x official styling patterns (`Frame` 9-slice, `style ... is ...`, `bar`/`vscrollbar`, ATL micro-interactions, `zorder` hierarchy, `Screen Optimization`, and `alt`/Self-Voicing accessibility), see [renpy-ui-styling-guide.md](./references/renpy-ui-styling-guide.md).

---

## 1. The 6 Pillars of Studio Game UI/UX

### Pillar 1 — Visual Identity & Mode Separation
- Maintain **one cohesive token palette** (paper/ink/accents) across all menus, HUDs, dialogue boxes, and codexes so the game never looks like mismatched templates.
- When a game alternates between **Story Mode** and **Interactive Workspace/Mini-Game Mode**, use a deliberate **surface polarity shift** (e.g., warm light editorial paper for story/manga vs. crisp dark IDE surface for hands-on challenges) so the player's brain switches modes instantaneously.

### Pillar 2 — Clear Visual Hierarchy & Zero Layout Jump
- Every screen must establish **3 clear levels of emphasis**: Primary Action (1 unmistakable CTA per view), Secondary Context (cards/tables/headers), and Muted Metadata (hints, counters, timestamps).
- **Zero Layout Jump across Tabs:** Keep top headers, dividers, and outer frames anchored at identical coordinates across every tab (`yfill True` on inner tab containers) so switching tabs never makes headers bounce vertically.

### Pillar 3 — High-Affordance Interactive Controls
- Never force the player to guess what is clickable or what the target goal is:
  - Always show **Expected vs. Actual** side by side in puzzle/data previews.
  - Provide bidirectional controls (`◀` / `▶` or explicit pickers) when cycling > 3 options so overshoot never punishes the player.
  - Label consequential buttons honestly (e.g., show mastery impact *before* clicking a final-tier hint).

### Pillar 4 — State Clarity & Feedback Within 100ms
- Every interactive control must clearly style **4 distinct states**: `idle`, `hover`, `selected`, and `insensitive` (disabled).
- Pair color with **explicit shape/icon/text** (`✓ PASS` / `✗ FAIL` / `• PENDING`) so colorblind players read status with 100% accuracy.
- Always style `bar` and `vscrollbar` explicitly when building custom themes without default generated PNGs—never leave invisible sliders or scrollbars.

### Pillar 5 — Modal Safety & Non-Blocking Micro-Feedback
- Lock a single, explicit **`zorder` table** for the entire game (`HUD < Interactive Workspace < Codex Overlay < Panel Overlay < Non-Blocking Toast < System Notify < Confirm Modal`).
- Never use `ShowMenu(...)` to open a reference codex over an active mini-game (it wipes transient state); always use a dedicated `modal True` overlay (`Show`/`Hide`) that preserves 100% of the player's draft.
- Transient rewards (affinity `+N ♪`, unlocks) must slide in cleanly on a non-blocking corner toast without hijacking dialogue clicks.

### Pillar 6 — Accessibility & Input Ergonomics From Day 1
- Support comfortable **mouse/touch AND keyboard** flows (`Enter` to confirm text inputs, `Esc` to close overlays).
- Respect user motion preferences (`persistent.reduce_motion` disables screen shakes/punches).
- Provide `alt` text on non-text icons, portraits, and imagebuttons so Ren'Py's built-in **Self-Voicing (`v` / `Shift+A`)** works naturally.

---

## 2. Standard UI/UX Design & Polish Workflow

1. **Audit Layout & Hierarchy:** Check visual balance at target resolution (`1920x1080`), text wrapping (`xsize` bounds on every dynamic text/composite), contrast ratios, and tab alignment stability.
2. **Design Token & Style Pass:** Centralize colors, fonts, borders, and reusable `style ... is ...` / 9-slice `Frame(...)` definitions—zero magic hex codes or magic pixel offsets scattered across screens.
3. **Micro-Interaction & Polish Pass:** Add purposeful ATL transitions (`on show`/`on hide` slide/fade, subtle hover lift, accessible error shake) while guarding every animation with `reduce_motion`.
4. **Ergonomics & Accessibility Pass:** Verify keyboard shortcuts (`Enter`/`Esc`), `alt` properties, colorblind-safe indicators, CJK+Latin font coverage, and Ren'Py Screen Optimization (`explicit params`, `const`, zero heavy compute in render).
