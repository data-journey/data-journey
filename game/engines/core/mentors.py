"""Cast constants every challenge shares: mentors, sprite expressions, pass feedback keys and hint deliverers."""

MENTOR_YARA = "yara"
MENTOR_LIA = "lia"

EXPR_BLUSH = "blush"
EXPR_EXCITED = "excited"
EXPR_EXPLAINING = "explaining"
EXPR_GRIN = "grin"
EXPR_HAPPY = "happy"
EXPR_PANIC = "panic"
EXPR_SHOCK = "shock"
EXPR_SMUG = "smug"

FEEDBACK_PASS_HIGH = "PASS_HIGH"
FEEDBACK_PASS_B = "PASS_B"

# Same hint deliverers as challenge 1: concept (Lia), scaffold (Yara), cheat sheet (Lia).
HINT_MENTOR_DISPATCH: dict[int, tuple[str, str]] = {
    1: (MENTOR_LIA, EXPR_EXPLAINING),
    2: (MENTOR_YARA, EXPR_EXPLAINING),
    3: (MENTOR_LIA, EXPR_GRIN),
}
