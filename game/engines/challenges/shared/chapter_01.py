"""Facts every Chapter 1 challenge shares."""

import re

ARC_INDEX_CH01 = 1

# Same brake as Chapter 0: Rank S needs at most this many failed tests.
CH01_MAX_FAILED_TESTS_FOR_S = 5
# One line with five blocks: going down the list one by one must cost the S.
CH01_ONE_LINE_MAX_FAILED_TESTS_FOR_S = 2
# `player[matches]`: the key of the card written without quotes.
BARE_MATCHES_KEY = re.compile(r"\[\s*matches\s*\]")
