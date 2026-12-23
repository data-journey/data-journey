"""Cast constants every challenge shares: mentors, sprite expressions, pass feedback keys and hint deliverers."""

from engines.core.contracts import MAX_HINT_TIER, MIN_HINT_TIER, MentorPose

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

SCAFFOLD_HINT_TIER = MIN_HINT_TIER + 1

# Same hint deliverers in every challenge: concept (Lia), scaffold (Yara), cheat sheet (Lia).
HINT_MENTOR_DISPATCH: dict[int, MentorPose] = {
    MIN_HINT_TIER: (MENTOR_LIA, EXPR_EXPLAINING),
    SCAFFOLD_HINT_TIER: (MENTOR_YARA, EXPR_EXPLAINING),
    MAX_HINT_TIER: (MENTOR_LIA, EXPR_GRIN),
}

# Who celebrates a pass: pass feedback key -> pose.
PASS_MENTORS_YARA: dict[str, MentorPose] = {
    FEEDBACK_PASS_HIGH: (MENTOR_YARA, EXPR_BLUSH),
    FEEDBACK_PASS_B: (MENTOR_YARA, EXPR_HAPPY),
}
PASS_MENTORS_LIA: dict[str, MentorPose] = {
    FEEDBACK_PASS_HIGH: (MENTOR_LIA, EXPR_EXCITED),
    FEEDBACK_PASS_B: (MENTOR_LIA, EXPR_GRIN),
}
