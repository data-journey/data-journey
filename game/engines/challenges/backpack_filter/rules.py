"""Vocabulary of the filter: conditions, actions, error codes and predicates."""

from collections.abc import Callable
from dataclasses import dataclass

from engines.core.contracts import ResultRow
from engines.core.mentors import EXPR_EXPLAINING, EXPR_PANIC, EXPR_SHOCK, EXPR_SMUG, MENTOR_LIA, MENTOR_YARA
from engines.data.datasets import ACTION_KEEP, ACTION_LOCK_SSR, ACTION_SELL, RARITY_C, RARITY_R, RARITY_SR, RARITY_SSR

COND_SSR = 'rarity == "SSR"'
COND_SR = 'rarity == "SR"'
COND_R = 'rarity == "R"'
COND_C = 'rarity == "C"'
COND_R_OR_SR = 'rarity in ("R", "SR")'
COND_ELSE = "ELSE"

KEYWORD_IF = "IF"
KEYWORD_ELIF = "ELIF"
KEYWORD_ELSE = "ELSE"

ACTION_NONE = "NONE"

# Keys of one rule of the player's draft: {RULE_CONDITION: COND_*, RULE_ACTION: ACTION_*}.
RULE_CONDITION = "condition"
RULE_ACTION = "action"

ERR_EMPTY_RULES = "EMPTY_RULES"
ERR_INVALID_RULE = "INVALID_RULE"
ERR_ELSE_BEFORE_IF = "ELSE_BEFORE_IF"
ERR_SSR_SOLD = "SSR_SOLD"
ERR_SSR_NOT_LOCKED = "SSR_NOT_LOCKED"
ERR_UNMATCHED_ITEM = "UNMATCHED_ITEM"
ERR_KEPT_ITEM_SOLD = "KEPT_ITEM_SOLD"
ERR_WRONG_ACTION = "WRONG_ACTION"


FILTER_FUNCTION_SIGNATURE = "def filter_item(rarity):"
DEFAULT_FILTER_FILE_LABEL = "bag_filter.py"

VALID_CONDITIONS: tuple[str, ...] = (
    COND_SSR,
    COND_SR,
    COND_R,
    COND_C,
    COND_R_OR_SR,
    COND_ELSE,
)

VALID_ACTIONS: tuple[str, ...] = (
    ACTION_LOCK_SSR,
    ACTION_KEEP,
    ACTION_SELL,
)

# Fields of a rule in the order the editor writes them, with the options of each one.
RULE_FIELD_OPTIONS: dict[str, tuple[str, ...]] = {
    RULE_CONDITION: VALID_CONDITIONS,
    RULE_ACTION: VALID_ACTIONS,
}

RULE_PREDICATES: dict[str, Callable[[str], bool]] = {
    COND_ELSE: lambda _rarity: True,
    COND_SSR: lambda rarity: rarity == RARITY_SSR,
    COND_SR: lambda rarity: rarity == RARITY_SR,
    COND_R: lambda rarity: rarity == RARITY_R,
    COND_C: lambda rarity: rarity == RARITY_C,
    COND_R_OR_SR: lambda rarity: rarity in (RARITY_R, RARITY_SR),
}

ERROR_MENTOR_DISPATCH: dict[str, tuple[str, str]] = {
    ERR_EMPTY_RULES: (MENTOR_LIA, EXPR_PANIC),
    ERR_INVALID_RULE: (MENTOR_LIA, EXPR_PANIC),
    ERR_ELSE_BEFORE_IF: (MENTOR_YARA, EXPR_SMUG),
    ERR_SSR_SOLD: (MENTOR_YARA, EXPR_SHOCK),
    ERR_SSR_NOT_LOCKED: (MENTOR_YARA, EXPR_EXPLAINING),
    ERR_UNMATCHED_ITEM: (MENTOR_LIA, EXPR_PANIC),
    ERR_KEPT_ITEM_SOLD: (MENTOR_LIA, EXPR_PANIC),
    ERR_WRONG_ACTION: (MENTOR_LIA, EXPR_PANIC),
}


STRUCTURAL_BLOCKERS: tuple[str, ...] = (ERR_EMPTY_RULES, ERR_INVALID_RULE)

# Item mismatches, most serious first: the first one found is the reaction shown.
ERROR_PRIORITY: tuple[str, ...] = (
    ERR_SSR_SOLD,
    ERR_SSR_NOT_LOCKED,
    ERR_UNMATCHED_ITEM,
    ERR_KEPT_ITEM_SOLD,
    ERR_WRONG_ACTION,
)


@dataclass(frozen=True, kw_only=True)
class FilterRow(ResultRow):
    """One item of the backpack: what the rules did with it vs what was expected."""

    item_id: int
    item_name: str
    rarity: str
    expected_action: str
    actual_action: str
