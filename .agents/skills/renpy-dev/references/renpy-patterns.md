# Ren'Py 8.x Battle-Tested Implementation Patterns

Reference snippets for common Visual Novel & interactive mini-game requirements.

---

## 1. Safe Mutable State + Dynamic Protagonist Name

```renpy
# game/state/player_state.rpy
default player_name = "Alex"
default player_role = "Novice"
default affinity = {
    "mentor_a": 0,
    "mentor_b": 0,
}
default unlocked_notes = []

# Immutable Character definitions reference dynamic variables via [interpolation]
define mc = Character("[player_name]", color="#4fc3f7")
define mentor_a = Character("Mentor A", color="#ff8a65")

init python:
    def add_affinity(char_id, delta):
        affinity[char_id] = affinity.get(char_id, 0) + delta

    def unlock_note(note_id):
        if note_id not in unlocked_notes:
            unlocked_notes.append(note_id)
```

---

## 2. Placeholder Images That Swap Seamlessly for Final Art

```renpy
# Define named placeholders early; when real PNGs are placed in game/images/,
# remove the placeholder block (or let file auto-discovery replace them).
image bg office_lobby = Composite(
    (1920, 1080),
    (0, 0), Solid("#1e2430"),
    (60, 60), Text("BG PLACEHOLDER: OFFICE LOBBY", size=42, color="#8fa1b3"),
)

image mentor_a neutral = Composite(
    (520, 820),
    (0, 0), Solid("#2e3440cc"),
    (40, 40), Text("MENTOR A\n(neutral)", size=36, color="#eceff4"),
)
```

---

## 3. Rollback-Safe Interactive Modal Screen Pattern

```renpy
# Calling a mini-game screen cleanly from narrative script:
label run_challenge_01:
    $ challenge_result = renpy.call_screen(
        "interactive_challenge_screen",
        challenge_id="ch00_filter",
    )
    $ renpy.checkpoint()
    if challenge_result.get("passed"):
        $ add_affinity("mentor_a", 2)
        jump ch00_success_reaction
```

**Rules for interactive screens:**
- Pass `challenge_id` (immutable string) as a parameter.
- Keep draft input, last output message, and current hint tier in `default` local screen variables.
- Trigger validation only inside a button `Function(...)` / custom `Action`, never during layout render.
- Return a simple serializable dict (`{"passed": True, "attempts": attempts, "hints_used": hint_tier}`) so Save/Load and rollback stay clean.

---

## 4. Safe User-Code Evaluation Checklist (`game/engines/`)

When letting players write Python code in-game:
1. Parse source with `ast.parse(code, mode="exec")`.
2. Walk the AST and reject disallowed node types (`Import`, `ImportFrom`, `Global`, `Nonlocal`, `Try` only if needed, attribute access starting with `__` like `__class__`, `__subclasses__`, `__builtins__`).
3. Provide a tiny safe `__builtins__` dictionary (`len`, `range`, `int`, `float`, `str`, `bool`, `list`, `dict`, `set`, `tuple`, `min`, `max`, `sum`, `abs`, `round`, `sorted`, `enumerate`, `zip`, `print` captured to buffer).
4. Enforce a max step / loop guard (or safe helper wrappers) to prevent accidental `while True:` freezes.
5. Catch `SyntaxError`, `NameError`, `TypeError`, `KeyError`, etc., and return a structured result:
   `{"ok": False, "error_type": "SyntaxError", "line": e.lineno, "friendly_message": "..."}`
   so the in-game mentor can react in character instead of crashing the engine.

---

## 5. Expressive Visual Novel Transforms (Game Feel)

```renpy
# Subtle anime-style hop when a character gets excited or surprised
transform hop:
    yoffset 0
    easein 0.08 yoffset -22
    easeout 0.08 yoffset 0
```

Usage in script:
```renpy
show mentor_a shock at center, hop
with vpunch
```
