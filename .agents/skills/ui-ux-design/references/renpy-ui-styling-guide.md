# Ren'Py 8.x UI Styling, 9-Slice Frames, ATL & Accessibility Guide

Distilled from official Ren'Py 8.x documentation (`https://www.renpy.org/doc/html/`) and production UI/UX best practices.

---

## 1. Reusable Style Architecture (`style ... is ...` + State Prefixes)

Define a small library of semantic styles in `gui.rpy` / `screens.rpy` instead of repeating inline styling on every button:

```renpy
style dj_button_base:
    padding (22, 12)
    background Solid(DJ_DARK_SURFACE)
    hover_background Solid("#283449")
    selected_background Solid("#1D4ED8")
    insensitive_background Solid("#1E293B88")

style dj_button_primary is dj_button_base:
    background Solid(DJ_CYAN)
    hover_background Solid("#7DD3FC")

style dj_button_base_text:
    font gui.name_text_font
    size 26
    idle_color DJ_LIGHT_TEXT
    hover_color DJ_CYAN
    selected_color DJ_GOLD
    insensitive_color "#64748B"
```

- **State Prefixes:** Always consider `idle_`, `hover_`, `selected_`, `selected_hover_`, and `insensitive_` so buttons feel tactile and disabled states are unmistakable.
- **Always Style `bar` & `vscrollbar`:** Custom themes without wizard-generated `gui/bar/*.png` must explicitly set `left_bar`, `right_bar`, `ysize` on `style bar` and `base_bar`, `thumb`, `xsize`, `unscrollable "hide"` on `style vscrollbar`.

---

## 2. 9-Slice Scaling (`Frame`) for Manga-Editorial Polish

When upgrading from flat `Solid(...)` placeholders to illustrated manga frames, speech bubbles, or rounded badges, always use **`Frame(image, left, top, right, bottom)`** (9-slice scaling):
- The 4 corners remain crisp and unstretched.
- Edges stretch in 1 axis only; the center fills cleanly to any container size.
- Example:
  ```renpy
  # Crisp ink-bordered manga panel frame with 16px unstretched corners:
  background Frame("gui/manga_card_frame.png", 16, 16, 16, 16)
  ```
- **Visual Craft Tip (Manga Editorial Feel):** Even before PNG frames exist, you can create sharp graphic borders using a nested 2-layer container (outer `Solid(DJ_INK)` with `padding (3, 3)` + inner `Solid(DJ_PAPER)`), giving crisp comic-panel framing with zero external image files!

---

## 3. ATL Micro-Interactions (Purposeful & Motion-Safe)

Use ATL (`transform`) sparingly for tactile delight:
- **Entrance/Exit:** fast `0.15–0.22s` `easeout` slide + fade (`on show` / `on hide`) on toasts and modal cards.
- **Character Energy:** subtle `hop` (`easein 0.08 yoffset -22` -> `easeout 0.08 yoffset 0`) on excited dialogue beats.
- **Critical Error Feedback:** short horizontal shake (`dj_mentor_shake`) gated strictly behind `not persistent.reduce_motion`.
- **Rule:** Never animate continuously during reading/coding (no distracting bobbing or flashing loops on text-heavy screens).

---

## 4. Screen Language Layout & Optimization Rules (Ren'Py 8.x Official)

- **Always declare explicit parameter lists** on screens (`screen my_screen(a, b=False):`) so Ren'Py's screen optimizer can analyze scope and cache constant parts.
- **Static `zorder` constants only:** Never use screen parameters inside `zorder` (e.g., `zorder (130 if is_overlay else 110)` fails because `zorder` evaluates before parameters enter scope!). Assign each screen one clear static constant in a single `zorder` hierarchy.
- **Never pass `xfill True` to `add`:** `Solid(color)` already expands horizontally inside `vbox` when given `ysize N` (`add Solid(DJ_INK) ysize 4`).
- **Avoid conflicting properties (`config.check_conflicting_properties = True`):** Never combine `xpos` + `xalign`, `ypos` + `yalign`, `xsize` + `xfill True`, or `ysize` + `yfill True` on the same displayable.
- **Text wrapping hygiene:** Always bound width (`xsize`) on `Text(...)` inside `Composite(...)` so long translated strings (especially EN/PT-BR) never clip past panel borders.

---

## 5. Native Ren'Py Accessibility (`alt` & Self-Voicing)

Ren'Py provides built-in accessibility via **`Shift+A`** and **`v` (Self-Voicing)**:
- Any non-text `imagebutton`, icon button (`▲`, `▼`, `◀`, `▶`, `✕`), or character portrait should include a clear, localized **`alt`** property (e.g., `alt _("Mover regra para cima")`) so screen readers announce its purpose clearly.
- Maintain strong contrast (WCAG AA+ >= 4.5:1 for body text) in both light editorial mode (`#1A233A` on `#FAF6EE` = ~14.7:1) and dark IDE mode (`#F1F5F9` on `#161B26` = ~15.4:1).
- Never encode status with color alone—always combine icon + label + color (`✓ PASS`, `✗ FAIL`, `• PENDING`).
