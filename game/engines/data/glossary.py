"""Manga Guide panels and Intern Notebook (Glossary) catalog.

Pure Python (zero renpy.* dependencies), localized in PT-BR, EN, and JA.
The slide-by-slide controller of the `manga_panel` screen is `engines.manga_guide.deck_session`.
"""

from collections.abc import Iterable
from dataclasses import dataclass

from engines.core.contracts import DEFAULT_LANGUAGE, LANG_EN, LANG_JA, LANG_PT_BR, LocalizedText, resolve_localized
from engines.core.mentors import EXPR_EXPLAINING, EXPR_PANIC, EXPR_SMUG, MENTOR_LIA, MENTOR_YARA

NOTE_ALGO_IF_ELSE = "algo_if_else"
NOTE_LOOP_ACCUMULATOR = "loop_accumulator"
NOTE_TESTING = "testing_debugging"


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


def _slide(image_tag, mentor_id, expression, heading, caption):
    """Compact builder for a Manga Guide slide: heading and caption as (pt_br, en, ja)."""
    return MangaPanelSlide(
        image_tag=image_tag,
        mentor_id=mentor_id,
        mentor_expression=expression,
        heading=dict(zip((LANG_PT_BR, LANG_EN, LANG_JA), heading, strict=True)),
        caption=dict(zip((LANG_PT_BR, LANG_EN, LANG_JA), caption, strict=True)),
    )


CH00_LOOP_ENTRY = GlossaryEntry(
    note_id=NOTE_LOOP_ACCUMULATOR,
    arc=0,
    title={
        LANG_PT_BR: "Laço `for` + acumulador",
        LANG_EN: "`for` loop + accumulator",
        LANG_JA: "`for` ループ + 累積変数",
    },
    summary={
        LANG_PT_BR: (
            "O `for item in items:` repete o bloco de dentro uma vez para cada item. Para somar, o total "
            "começa antes do laço (`total = 0`), cresce dentro dele (`total += ...`) e é devolvido depois "
            "(`return total`). Um `if` dentro do laço decide quem entra na soma."
        ),
        LANG_EN: (
            "`for item in items:` repeats the block inside it once for every item. To add things up, the total "
            "starts before the loop (`total = 0`), grows inside it (`total += ...`) and is returned after it "
            "(`return total`). An `if` inside the loop decides who counts."
        ),
        LANG_JA: (
            "`for item in items:` は中のブロックをアイテムごとに1回ずつ繰り返す。合計するときは、total を"
            "ループの前で始め（`total = 0`）、中で増やし（`total += ...`）、後で返す（`return total`）。"
            "ループの中の `if` が、誰を合計に入れるかを決める。"
        ),
    },
    key_syntax=(
        "total = 0\n"
        "for item in items:\n"
        "    if <condition>:\n"
        "        total += item[\"sell_gold\"]\n"
        "return total"
    ),
    slides=(
        _slide(
            "manga ch00_p5_loop", MENTOR_LIA, EXPR_EXPLAINING,
            ("Uma conta, 200 mil mochilas", "One sum, 200,000 backpacks", "計算は1回、バッグは20万個"),
            (
                "Você escreve a conta uma vez e o `for item in items:` repete para cada item. Tipo auto-battle!",
                "You write the math once and `for item in items:` repeats it for every item. Like auto-battle!",
                "計算は1回書くだけ。`for item in items:` がアイテムごとに繰り返してくれる。オートバトルみたいに！",
            ),
        ),
        _slide(
            "manga ch00_p6_accumulator", MENTOR_YARA, EXPR_EXPLAINING,
            ("O placar: o acumulador", "The scoreboard: the accumulator", "スコアボード：累積変数"),
            (
                "`total = 0` antes do laço. Dentro, `total += item[\"sell_gold\"]` soma em cima do que já tinha. "
                "Rastro: 0 → 10 → 35.",
                "`total = 0` before the loop. Inside, `total += item[\"sell_gold\"]` adds on top of what was "
                "there. Trace: 0 → 10 → 35.",
                "ループの前に `total = 0`。中で `total += item[\"sell_gold\"]` が今までの値に足していく。"
                "流れ：0 → 10 → 35。",
            ),
        ),
        _slide(
            "manga ch00_p7_loop_trap", MENTOR_LIA, EXPR_PANIC,
            ("A pegadinha do auto-battle!", "The auto-battle trap!", "オートバトルの落とし穴！"),
            (
                "Com o `total = 0` dentro do `for`, o placar zera a cada round. Com o `return` dentro, a luta "
                "acaba no primeiro item.",
                "Put `total = 0` inside the `for` and the score resets every round. Put the `return` inside "
                "and the fight ends on the first item.",
                "`total = 0` を `for` の中に置くと、毎ラウンドでスコアがリセット。`return` を中に置くと、"
                "最初のアイテムで戦闘終了。",
            ),
        ),
        _slide(
            "manga ch00_p8_filter_sum", MENTOR_YARA, EXPR_SMUG,
            ("O porteiro", "The doorkeeper", "門番"),
            (
                "Um `if` dentro do `for` decide quem entra na soma. Só os C. Abre o notebook.",
                "An `if` inside the `for` decides who gets into the sum. Only the C items. Open the notebook.",
                "`for` の中の `if` が、誰を合計に入れるかを決める。Cだけよ。ノートPCを開いて。",
            ),
        ),
    ),
)

CH00_TESTING_ENTRY = GlossaryEntry(
    note_id=NOTE_TESTING,
    arc=0,
    title={
        LANG_PT_BR: "Testes e depuração",
        LANG_EN: "Testing and debugging",
        LANG_JA: "テストとデバッグ",
    },
    summary={
        LANG_PT_BR: (
            "Um teste é uma entrada conhecida mais o resultado esperado. Um verde sozinho não prova nada: teste "
            "casos diferentes (cheia, sem SSR, vazia). Cada ✗ é uma pista: compare Esperado e Obtido, mude só a "
            "linha culpada e rode tudo de novo."
        ),
        LANG_EN: (
            "A test is a known input plus the expected result. One green alone proves nothing: test different "
            "cases (full, no SSR, empty). Every ✗ is a clue: compare Expected and Got, change only the guilty "
            "line and run everything again."
        ),
        LANG_JA: (
            "テストとは、決まった入力と期待する結果のセット。緑が1つだけでは何も証明できないから、別のケース"
            "（全部・SSRなし・空）も試す。✗ はヒント。期待値と実際の値を比べて、"
            "犯人の行だけ直し、全部もう一度実行する。"
        ),
    },
    key_syntax=(
        "assert count_ssr(full_bag) == 1\n"
        "assert count_ssr(no_ssr_bag) == 0\n"
        "assert count_ssr([]) == 0"
    ),
    slides=(
        _slide(
            "manga ch00_p9_test_case", MENTOR_YARA, EXPR_SMUG,
            ("\"Funcionou na minha máquina\"", "\"It worked on my machine\"", "「私のPCでは動いた」"),
            (
                "Um teste é a entrada conhecida mais o resultado esperado. Se o obtido bater, ✓.",
                "A test is a known input plus the expected result. If what you get matches, ✓.",
                "テストとは、決まった入力と期待する結果。実際の値が一致したら ✓。",
            ),
        ),
        _slide(
            "manga ch00_p10_edge_cases", MENTOR_LIA, EXPR_PANIC,
            ("Um verde não prova nada!", "One green proves nothing!", "緑1つじゃ何も証明できない！"),
            (
                "Tem que testar casos diferentes (cheia, sem SSR, vazia), porque cada bug só aparece em alguns.",
                "You have to test different cases (full, no SSR, empty), because each bug only shows up in some.",
                "別のケース（全部・SSRなし・空）も試さなきゃ。バグは一部のケースでしか出てこないから。",
            ),
        ),
        _slide(
            "manga ch00_p11_read_failure", MENTOR_YARA, EXPR_EXPLAINING,
            ("Leia o ✗ como pista", "Read the ✗ as a clue", "✗ はヒントとして読む"),
            (
                "Obteve 0 quando esperava 1? A condição está errada. Somou só o 1º item? O `return` está dentro "
                "do `for`.",
                "Got 0 when you expected 1? The condition is wrong. Only added the 1st item? The `return` is "
                "inside the `for`.",
                "1のはずが0？条件が間違ってる。最初のアイテムしか足されてない？`return` が `for` の中にある。",
            ),
        ),
        _slide(
            "manga ch00_p12_minimal_fix", MENTOR_LIA, EXPR_EXPLAINING,
            ("Conserta o mínimo", "Fix the minimum", "直すのは最小限"),
            (
                "Muda só a linha culpada e roda tudo de novo. 6 verdes = pronto.",
                "Change only the guilty line and run everything again. 6 greens = done.",
                "犯人の行だけ直して、全部もう一度実行。緑が6つで完成。",
            ),
        ),
    ),
)


CH00_ENTRIES = (CH00_ALGO_ENTRY, CH00_LOOP_ENTRY, CH00_TESTING_ENTRY)

class GlossaryCatalog:
    """Central catalog for Manga Guide lessons and Intern Notebook entries."""

    def __init__(self, entries: Iterable[GlossaryEntry] | None = None) -> None:
        catalog_entries = list(entries) if entries is not None else list(CH00_ENTRIES)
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
