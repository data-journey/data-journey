"""Resumo de "onde eu parei": o que ele guarda e quando aparece sozinho.

As linhas de cada episódio estão em `engines/screenplay/recaps.py`.
Spec: openspec/changes/add-return-recap/proposal.md
"""

from dataclasses import dataclass

from engines.core.contracts import LocalizedText

DAYS_AWAY = 3
SECONDS_PER_DAY = 24 * 60 * 60


@dataclass(frozen=True)
class Recap:
    """O que já tinha acontecido quando o episódio começou e o que o protagonista quer nele."""

    happened: LocalizedText
    wants: LocalizedText


def is_back_after_days(last_played, now):
    """True depois de 3 dias ou mais sem jogar. Sem registro, ou com o relógio atrasado, não mostra."""
    return last_played is not None and now - last_played >= DAYS_AWAY * SECONDS_PER_DAY
