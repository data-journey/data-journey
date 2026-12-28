---
name: renpy-dev
description: >-
  Senior Ren'Py Technical Director guidelines, architecture patterns, rollback-safe screen
  design, pure-Python mini-game sandboxing, cross-platform packaging rules, and QA workflows
  for building Visual Novels and interactive Python-powered games in Ren'Py 8.x. Use when
  creating, editing, debugging, or reviewing any Ren'Py project (.rpy scripts, screens,
  custom Python modules, placeholders, or builds).
---

# Senior Ren'Py 8.x Technical Director Skill

Reusable architecture, coding guardrails, and QA standards for any **Ren'Py 8.x** project—from pure Visual Novels to interactive mini-game, RPG, or educational hybrids.

> **Anti-Hallucination Official Knowledge Base (Read Before Coding `.rpy`):** [renpy-official-kb.md](./references/renpy-official-kb.md) — verified Ren'Py 8.x official docs (`renpy.org/doc/html/`) covering `zorder`, `Function` vs `Action`, `Frame` 9-slice, `layeredimage`, `config.history_length`, `auto_voice`, `Character` callbacks, `alt`/Self-Voicing, and embedded font rules.
> For concrete code patterns (rollback-safe screens, safe AST sandbox, placeholder definitions, and cross-platform rules), see [renpy-patterns.md](./references/renpy-patterns.md).

---

## 1. State Management (`define` vs `default` vs `persistent`) — Critical Rule

Misusing state declarations is the #1 cause of broken saves, rollback crashes, and lost unlocks in Ren'Py:

- **`define`** — **Immutable constants only:** config settings, transforms, audio aliases, and `Character(...)` objects (`define mc = Character("[player_name]")`). Never mutate a `define` variable at runtime.
- **`default`** — **All mutable per-playthrough state:** player name, stats, affinity/relationship dicts, inventory, quest flags, chapter progress, unlocked in-run notes (`default affinity = {"lead": 0}`). Automatically integrates with Save/Load, rollback, and future save-file upgrades.
- **`persistent.*`** — **Cross-playthrough account data:** CG gallery unlocks, global codex/glossary unlocks, completed endings, or custom accessibility preferences (`persistent.unlocked_endings`).

---

## 2. Modular Project Architecture

Separate narrative scripting, UI presentation, mutable state, and Python simulation/validation logic from day one:

```text
game/
├── script.rpy           # Entry point (label start) and high-level chapter routing
├── options.rpy          # Build metadata, resolution (default 1920x1080), packaging rules
├── gui.rpy              # GUI styling, dialogue box theme, typography
├── state/               # Centralized `default` variables and state helper functions
├── chapters/            # Isolated narrative scripts per chapter/route (.rpy)
├── screens/             # Custom UI screens in Ren'Py Screen Language (.rpy)
├── engines/             # Pure Python 3 modules for mini-games, validators, or systems (.py)
├── images/              # backgrounds/, characters/, cg/, ui/ (stable filenames)
└── audio/               # bgm/, sfx/, voice/
```

### Pure Python Engine Isolation (`game/engines/`)
- Keep complex logic (mini-games, puzzle evaluators, parsers, state machines, mocks, simulators) in **pure Python `.py` modules** with zero direct dependency on `renpy.*` runtime whenever possible.
- Import and invoke them from `init python:` or thin `.rpy` bridge wrappers.
- Organize `engines/` as packages by responsibility (each subfolder with an `__init__.py`; Ren'Py imports packages under `game/` normally), one package per mini-game split into small single-purpose modules (rules, content, engine, session). Never let one module hold the evaluator, the UI ViewModel and the texts together.
- **Payoff:** All core logic can be verified in milliseconds using standard `unittest` / `pytest` outside the Ren'Py launcher.

---

## 3. Screen Language & Rollback Safety

- **Explicit parameter lists:** Always declare parameters on reusable screens (`screen codex_popup(entries, active_id=None):`) rather than reading arbitrary globals.
- **Screen-local transient state:** Use `default` inside `screen` blocks for UI-only state (draft text input, selected tab, active hint tier).
- **No heavy work during render:** Never execute SQL queries, AST parsing, file I/O, or loops over large datasets directly inside displayable layout evaluation; run them inside button `Action` callbacks or Python helpers.
- **Never leak non-`None` returns from `Function(...)` inside `call screen`:** In Ren'Py, `Function(fn)` returns `fn`'s return value directly to `renpy.ui.interact()`, which immediately closes `call screen` if `fn` returns `bool`, `str`, or an object! Wrap mutating ViewModel/Session callbacks in a custom `Action` subclass that calls `renpy.restart_interaction()` and returns `None`, and keep screen `zorder` values as static constants (since `zorder` is evaluated before screen parameters are bound).
- **Rollback hygiene:** When entering modal mini-games via `call screen ...`, manage state transitions cleanly and consider `renpy.checkpoint()` after completion so rolling back behaves predictably without corrupting scores or repeating rewards infinitely.
- **User-code sandboxing (coding mini-games):** Always parse with `ast`, enforce a strict node/builtin allowlist, block imports/filesystem/network access, bound loop iterations, and translate raw exceptions into friendly in-game messages.

---

## 4. Platform & Packaging Compatibility Rules

Decide dependencies according to target platforms early:
- **Universal (Windows / macOS / Linux / Android / Web):** Pure Python 3 standard library (`json`, `ast`, `re`, `math`, `dataclasses`, etc.). **`sqlite3` is not included** in the Ren'Py 8.6.2 SDK Python (checked on Windows): it imports in system Python, hiding the failure. Test imports with the SDK's own `python`.
- **Desktop-Only Caution (Native C/C++ Wheels):** Native binary libraries (e.g., `duckdb`, `numpy`, compiled C extensions) require platform-specific wheels and generally **do not work cleanly on Web (WASM) or Android** without special builds. Keep an adapter/fallback layer if multi-platform support matters.
- **Never ship external runtimes:** Never require players to install Java/JVM, Docker, or external DB servers for a Visual Novel. Use pure-Python educational simulators instead.

---

## 5. Assets, Game Feel & Placeholder Discipline

- **Placeholders never block gameplay:** Define named `image` placeholders (`Solid(...)`, `Composite(...)`, or temporary PNGs) using the **final target filenames** (`images/characters/<id>_<expr>.png`, `images/backgrounds/<loc>.png`) so swapping in final art requires zero script changes.
- **Expressive Visual Novel Polish:** Pair dialogue beats with purposeful transitions (`with dissolve`, `with vpunch` for shock/comedy, `with hpunch` for gags), subtle ATL character entrance/bounce transforms, and distinct audio channels (`music`, `sound`, `voice`).
- **Multi-Language (i18n) & Voice Acting Readiness:** When targeting multiple languages (especially Latin + CJK such as EN/PT/JA), configure a unified CJK+Latin font (e.g., `Noto Sans JP`, `M PLUS 1p`), wrap all UI/screen strings in `_("...")`, store translations in `game/tl/<lang>/`, localize dynamic Python challenge strings separately from universal code syntax, and wire `define config.auto_voice = "audio/voice/{id}.ogg"` early (recording final full voice acting only after script freeze). Translation pitfalls: `_()` only marks a string that is shown whole (format in Python with `__()`, which translates immediately); interpolate a translated value with `[var!t]`; `text ... substitute False` never translates, so pass it already-translated text; when the base language is not English, add `game/tl/None/` (`translate None strings:`) for Ren'Py's built-in confirm/accessibility strings.
- **License Ledger:** Track every external font, sprite pack, background, BGM, and SFX source and license in a dedicated `CREDITS.md` or `LICENSES.md`.

---

## 6. Mandatory QA Gate

Before marking any feature, screen, or chapter done:
1. **Run Python unit tests:** Execute `python -m unittest` (or `pytest`) covering `game/engines/` (including edge cases and malformed player inputs).
2. **Run Ren'Py Lint:** Run `renpy <project_path> lint` (or *Check Script (Lint)* in Ren'Py Launcher) and fix all warnings/errors (missing labels, undefined variables, bad tags, missing images).
3. **Test Save/Load & Rollback:** Save before and after interactive screens, reload, and roll back to verify zero state corruption.
4. **Sync Project Docs:** Check off completed tasks and update `openspec/` or `docs/` if behavior evolved.
