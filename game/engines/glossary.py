"""Manga Guide panels and Intern Notebook (Glossary) catalog + deck controller.

Pure Python (zero renpy.* dependencies), localized in PT-BR, EN, and JA.
"""

from collections.abc import Iterable
from dataclasses import dataclass

from engines.contracts import resolve_localized


@dataclass(frozen=True)
class MangaPanelSlide:
    image_tag: str
    mentor_id: str
    mentor_expression: str
    heading: dict[str, str]
    caption: dict[str, str]


@dataclass(frozen=True)
class GlossaryEntry:
    note_id: str
    arc: int
    title: dict[str, str]
    summary: dict[str, str]
    key_syntax: str
    slides: tuple[MangaPanelSlide, ...]


CH00_ALGO_ENTRY = GlossaryEntry(
    note_id="algo_if_else",
    arc=0,
    title={
        "pt_br": "Algoritmos: Entrada → IF / ELSE → Saída",
        "en": "Algorithms: Input → IF / ELSE → Output",
        "ja": "アルゴリズム：入力 → IF / ELSE → 出力",
    },
    summary={
        "pt_br": (
            "Um algoritmo é uma sequência exata de regras executadas de cima para baixo. "
            "No Filtro de Mochila, cada item entra com sua etiqueta `rarity`, passa pelas "
            "condições `IF / ELIF / ELSE` (a primeira verdadeira vence!) e sai com a ação "
            "`LOCK_SSR`, `KEEP` ou `SELL`."
        ),
        "en": (
            "An algorithm is an exact sequence of rules executed top-to-bottom. "
            "In the Backpack Filter, each item enters with its `rarity` label, passes through "
            "`IF / ELIF / ELSE` checks (first match wins!), and exits with `LOCK_SSR`, `KEEP`, or `SELL`."
        ),
        "ja": (
            "アルゴリズムとは、上から下へ順番に実行される明確なルールの列です。"
            "バックパックフィルターでは、各アイテムの `rarity` を `IF / ELIF / ELSE` で判定し"
            "（最初に一致した条件が優先）、"
            "`LOCK_SSR`・`KEEP`・`SELL` のいずれかを出力します。"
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
            mentor_id="lia",
            mentor_expression="explaining",
            heading={
                "pt_br": "O que é um Algoritmo?",
                "en": "What Is an Algorithm?",
                "ja": "アルゴリズムって何？",
            },
            caption={
                "pt_br": (
                    "Lia: Pensa numa receita de poção no RPG! O computador não 'adivinha' sua "
                    "intenção — ele só pega a Entrada (item), aplica as Regras e devolve a Saída (ação)."
                ),
                "en": (
                    "Lia: Think of an RPG potion recipe! Computers don't 'guess' what you meant — "
                    "they take an Input (item), run your Rules, and return an Output (action)."
                ),
                "ja": (
                    "リア：RPGのポーションレシピと同じ！コンピュータは気持ちを察してくれないから、"
                    "入力（アイテム）→ ルール → 出力（アクション）をきっちり渡すんだよ！"
                ),
            },
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p2_if_else",
            mentor_id="yara",
            mentor_expression="explaining",
            heading={
                "pt_br": "A Encruzilhada do IF / ELSE",
                "en": "The IF / ELSE Crossroads",
                "ja": "IF / ELSE の分岐点",
            },
            caption={
                "pt_br": (
                    'Yara: Cada item chega com a etiqueta `rarity`: `"C"`, `"R"`, `"SR"` ou `"SSR"`. '
                    "O `IF` testa uma condição; se der falso, o fluxo desce para o próximo `ELIF` ou `ELSE`."
                ),
                "en": (
                    'Yara: Every item carries a `rarity` tag: `"C"`, `"R"`, `"SR"`, or `"SSR"`. '
                    "`IF` checks a condition; if it is false, execution falls through to the next `ELIF` or `ELSE`."
                ),
                "ja": (
                    'ヤラ：各アイテムには `rarity`（`"C"`・`"R"`・`"SR"`・`"SSR"`）が付いているわ。'
                    "`IF` が条件を判定し、合わなければ次の `ELIF` や `ELSE` に進むの。"
                ),
            },
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p3_order",
            mentor_id="lia",
            mentor_expression="panic",
            heading={
                "pt_br": "A Pegadinha da Ordem!",
                "en": "The Rule-Order Trap!",
                "ja": "順番の落とし穴！",
            },
            caption={
                "pt_br": (
                    "Lia: História real — um dia eu coloquei `ELSE` no topo antes de checar `SSR` e "
                    "quase apaguei a espada lendária do CEO! A primeira regra que bater vence; `ELSE` fica sempre no "
                    "final."
                ),
                "en": (
                    "Lia: True story — I once put `ELSE` at the top before checking `SSR` and almost "
                    "deleted the CEO's legendary sword! First matching rule wins, so `ELSE` always goes last."
                ),
                "ja": (
                    "リア：実話なんだけど、昔 `ELSE` を一番上に置いて社長の伝説の剣を消しそうになったの！"
                    "最初に一致したルールが勝つから、`ELSE` は必ず一番下に置こうね！"
                ),
            },
        ),
        MangaPanelSlide(
            image_tag="manga ch00_p4_spec",
            mentor_id="yara",
            mentor_expression="smug",
            heading={
                "pt_br": "Contrato do Teste da PixelNeko",
                "en": "PixelNeko Test Contract",
                "ja": "PixelNeko テスト仕様",
            },
            caption={
                "pt_br": (
                    'Yara: Regras finais do filtro — `"SSR"` recebe `"LOCK_SSR"`, `"R"` e `"SR"` '
                    'recebem `"KEEP"`, e o resto (`ELSE`) recebe `"SELL"`. Sem desculpas. Abre o notebook.'
                ),
                "en": (
                    'Yara: Final contract — `"SSR"` gets `"LOCK_SSR"`, `"R"` and `"SR"` get `"KEEP"`, '
                    'and everything else (`ELSE`) gets `"SELL"`. No excuses. Open the laptop.'
                ),
                "ja": (
                    'ヤラ：最終仕様よ。`"SSR"` は `"LOCK_SSR"`、`"R"` と `"SR"` は `"KEEP"`、'
                    'それ以外（`ELSE`）は `"SELL"`。言い訳はなし。ノートPCを開きなさい。'
                ),
            },
        ),
    ),
)


class GlossaryCatalog:
    """Central catalog for Manga Guide lessons and Intern Notebook entries."""

    def __init__(self, entries: Iterable[GlossaryEntry] | None = None) -> None:
        items = list(entries) if entries is not None else [CH00_ALGO_ENTRY]
        self._entries: dict[str, GlossaryEntry] = {e.note_id: e for e in items}

    def get(self, note_id: str) -> GlossaryEntry:
        if note_id not in self._entries:
            raise KeyError(f"Unknown glossary note_id: {note_id}")
        return self._entries[note_id]

    def has(self, note_id: str) -> bool:
        return note_id in self._entries

    def list_unlocked(self, unlocked_ids: Iterable[str]) -> list[GlossaryEntry]:
        unlocked_set = set(unlocked_ids)
        return [entry for nid, entry in self._entries.items() if nid in unlocked_set]

    def render_entry(self, note_id: str, language: str | None = "pt_br") -> dict[str, object]:
        entry = self.get(note_id)
        return {
            "note_id": entry.note_id,
            "arc": entry.arc,
            "title": resolve_localized(entry.title, language),
            "summary": resolve_localized(entry.summary, language),
            "key_syntax": entry.key_syntax,
            "slide_count": len(entry.slides),
        }


class MangaDeckSession:
    """Testable ViewModel/Controller for the `manga_panel` slide screen."""

    def __init__(self, entry: GlossaryEntry) -> None:
        if not entry.slides:
            raise ValueError("GlossaryEntry must have at least 1 slide.")
        self.entry = entry
        self.index: int = 0

    @property
    def total_pages(self) -> int:
        return len(self.entry.slides)

    @property
    def page_number(self) -> int:
        return self.index + 1

    @property
    def is_first(self) -> bool:
        return self.index == 0

    @property
    def is_last(self) -> bool:
        return self.index >= self.total_pages - 1

    def next_page(self) -> bool:
        if self.is_last:
            return False
        self.index += 1
        return True

    def prev_page(self) -> bool:
        if self.is_first:
            return False
        self.index -= 1
        return True

    def current_slide_view(self, language: str | None = "pt_br") -> dict[str, str]:
        slide = self.entry.slides[self.index]
        return {
            "image_tag": slide.image_tag,
            "mentor_id": slide.mentor_id,
            "mentor_expression": slide.mentor_expression,
            "heading": resolve_localized(slide.heading, language),
            "caption": resolve_localized(slide.caption, language),
            "entry_title": resolve_localized(self.entry.title, language),
        }


DEFAULT_GLOSSARY = GlossaryCatalog()
