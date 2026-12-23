"""Manga Guide panels and Intern Notebook (Glossary) catalog.

Pure Python (zero renpy.* dependencies), localized in PT-BR, EN, and JA.
The slide-by-slide controller of the `manga_panel` screen is `engines.manga_guide.deck_session`.
"""

from collections.abc import Iterable
from dataclasses import dataclass

from engines.core.contracts import DEFAULT_LANGUAGE, LANG_EN, LANG_JA, LANG_PT_BR, LocalizedText, resolve_localized
from engines.core.mentors import EXPR_EXPLAINING, EXPR_PANIC, EXPR_SMUG, MENTOR_LIA, MENTOR_YARA

NOTE_ALGO_IF_ELSE = "algo_if_else"


@dataclass(frozen=True)
class MangaPanelSlide:
    """One page of a Manga Guide lesson: art, the mentor who explains it and her words."""

    image_tag: str
    mentor_id: str
    mentor_expression: str
    heading: LocalizedText
    caption: LocalizedText


@dataclass(frozen=True)
class GlossaryEntry:
    """One Notebook note and the Manga Guide slides that teach it."""

    note_id: str
    arc: int
    title: LocalizedText
    summary: LocalizedText
    key_syntax: str
    slides: tuple[MangaPanelSlide, ...]


@dataclass(frozen=True)
class GlossaryEntryView:
    """A note resolved in one language, as the Notebook screen shows it."""

    note_id: str
    arc: int
    title: str
    summary: str
    key_syntax: str
    slide_count: int


CH00_ALGO_ENTRY = GlossaryEntry(
    note_id=NOTE_ALGO_IF_ELSE,
    arc=0,
    title={
        LANG_PT_BR: "Algoritmos: Entrada → IF / ELSE → Saída",
        LANG_EN: "Algorithms: Input → IF / ELSE → Output",
        LANG_JA: "アルゴリズム：入力 → IF / ELSE → 出力",
    },
    summary={
        LANG_PT_BR: (
            "Um algoritmo é uma sequência exata de regras executadas de cima para baixo. "
            "No Filtro de Mochila, cada item entra com sua etiqueta rarity, passa pelas "
            "condições IF / ELIF / ELSE (a primeira verdadeira vence!) e sai com a ação "
            "LOCK_SSR, KEEP ou SELL."
        ),
        LANG_EN: (
            "An algorithm is an exact sequence of rules executed top-to-bottom. "
            "In the Backpack Filter, each item enters with its rarity label, passes through "
            "IF / ELIF / ELSE checks (first match wins!), and exits with LOCK_SSR, KEEP, or SELL."
        ),
        LANG_JA: (
            "アルゴリズムとは、上から下へ順番に実行される明確なルールの列です。"
            "バックパックフィルターでは、各アイテムの rarity を IF / ELIF / ELSE で判定し"
            "（最初に一致した条件が優先）、"
            "LOCK_SSR・KEEP・SELL のいずれかを出力します。"
        ),
    },
    # Code-style tokens stay in plain English in every language (AGENTS.md / GAP-B5).
    key_syntax=(
        "IF <priority_condition> -> <action>\n"
        "ELIF <next_condition>   -> <action>\n"
        "ELSE                    -> <default_action>"
    ),
    slides=(
        MangaPanelSlide(
            image_tag="manga ch00_p1_input",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_EXPLAINING,
            heading={
                LANG_PT_BR: "O que é um Algoritmo?",
                LANG_EN: "What Is an Algorithm?",
                LANG_JA: "アルゴリズムって何？",
            },
            caption={
                LANG_PT_BR: (
                    "Pensa numa receita de poção no RPG! O computador não 'adivinha' sua "
                    "intenção — ele só pega a Entrada (item), aplica as Regras e devolve a Saída (ação)."
                ),
                LANG_EN: (
                    "Think of an RPG potion recipe! Computers don't 'guess' what you meant — "
                    "they take an Input (item), run your Rules, and return an Output (action)."
                ),
                LANG_JA: (
                    "RPGのポーションレシピと同じ！コンピュータは気持ちを察してくれないから、"
                    "入力（アイテム）→ ルール → 出力（アクション）をきっちり渡すんだよ！"
                ),
            },
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p2_if_else",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_EXPLAINING,
            heading={
                LANG_PT_BR: "A Encruzilhada do IF / ELSE",
                LANG_EN: "The IF / ELSE Crossroads",
                LANG_JA: "IF / ELSE の分岐点",
            },
            caption={
                LANG_PT_BR: (
                    'Cada item chega com a etiqueta rarity: "C", "R", "SR" ou "SSR". '
                    "O IF testa uma condição; se der falso, o fluxo desce para o próximo ELIF ou ELSE."
                ),
                LANG_EN: (
                    'Every item carries a rarity tag: "C", "R", "SR", or "SSR". '
                    "IF checks a condition; if it is false, execution falls through to the next ELIF or ELSE."
                ),
                LANG_JA: (
                    '各アイテムには rarity（"C"・"R"・"SR"・"SSR"）が付いているわ。'
                    "IF が条件を判定し、合わなければ次の ELIF や ELSE に進むの。"
                ),
            },
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p3_order",
            mentor_id=MENTOR_LIA,
            mentor_expression=EXPR_PANIC,
            heading={
                LANG_PT_BR: "A Pegadinha da Ordem!",
                LANG_EN: "The Rule-Order Trap!",
                LANG_JA: "順番の落とし穴！",
            },
            caption={
                LANG_PT_BR: (
                    "História real — um dia eu coloquei ELSE no topo antes de checar SSR e "
                    "quase apaguei a espada lendária do CEO! A primeira regra que bater vence; ELSE fica sempre no "
                    "final."
                ),
                LANG_EN: (
                    "True story — I once put ELSE at the top before checking SSR and almost "
                    "deleted the CEO's legendary sword! First matching rule wins, so ELSE always goes last."
                ),
                LANG_JA: (
                    "実話なんだけど、昔 ELSE を一番上に置いて社長の伝説の剣を消しそうになったの！"
                    "最初に一致したルールが勝つから、ELSE は必ず一番下に置こうね！"
                ),
            },
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p4_spec",
            mentor_id=MENTOR_YARA,
            mentor_expression=EXPR_SMUG,
            heading={
                LANG_PT_BR: "Contrato do Teste da PixelNeko",
                LANG_EN: "PixelNeko Test Contract",
                LANG_JA: "PixelNeko テスト仕様",
            },
            caption={
                LANG_PT_BR: (
                    'Regras finais do filtro — "SSR" recebe "LOCK_SSR", "R" e "SR" '
                    'recebem "KEEP", e o resto (ELSE) recebe "SELL". Sem desculpas. Abre o notebook.'
                ),
                LANG_EN: (
                    'Final contract — "SSR" gets "LOCK_SSR", "R" and "SR" get "KEEP", '
                    'and everything else (ELSE) gets "SELL". No excuses. Open the laptop.'
                ),
                LANG_JA: (
                    '最終仕様よ。"SSR" は "LOCK_SSR"、"R" と "SR" は "KEEP"、'
                    'それ以外（ELSE）は "SELL"。言い訳はなし。ノートPCを開きなさい。'
                ),
            },
        ),
    ),
)


class GlossaryCatalog:
    """Central catalog for Manga Guide lessons and Intern Notebook entries."""

    def __init__(self, entries: Iterable[GlossaryEntry] | None = None) -> None:
        catalog_entries = list(entries) if entries is not None else [CH00_ALGO_ENTRY]
        self._entries: dict[str, GlossaryEntry] = {entry.note_id: entry for entry in catalog_entries}

    def get(self, note_id: str) -> GlossaryEntry:
        if note_id not in self._entries:
            raise KeyError(f"Unknown glossary note_id: {note_id}")
        return self._entries[note_id]

    def has(self, note_id: str) -> bool:
        return note_id in self._entries

    def list_unlocked(self, unlocked_ids: Iterable[str]) -> list[GlossaryEntry]:
        unlocked_set = set(unlocked_ids)
        return [entry for note_id, entry in self._entries.items() if note_id in unlocked_set]

    def render_entry(self, note_id: str, language: str | None = DEFAULT_LANGUAGE) -> GlossaryEntryView:
        entry = self.get(note_id)
        return GlossaryEntryView(
            note_id=entry.note_id,
            arc=entry.arc,
            title=resolve_localized(entry.title, language),
            summary=resolve_localized(entry.summary, language),
            key_syntax=entry.key_syntax,
            slide_count=len(entry.slides),
        )


DEFAULT_GLOSSARY = GlossaryCatalog()
