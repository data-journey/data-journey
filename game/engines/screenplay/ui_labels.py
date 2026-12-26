"""Short UI labels of the challenge screens: the screenplay's words that are not a mentor line.

Why the Complete button is locked, slot names, "inside the for", test case names...
Every player-facing word of a challenge lives in `screenplay/`; rules and Sessions only
hold the ids these tables are keyed by.
"""

from engines.challenges.backpack_filter.content import CHALLENGE_ID_CH00
from engines.challenges.fix_functions.content import CHALLENGE_ID_FIX_FUNCTIONS
from engines.challenges.fix_functions.rules import CASE_EMPTY, CASE_FULL_BACKPACK, CASE_NO_SSR, CASE_RARE_ONLY
from engines.challenges.loop_sum.content import CHALLENGE_ID_LOOP_SUM
from engines.challenges.loop_sum.rules import (
    ENTERED_NO,
    ENTERED_SKIPPED,
    ENTERED_YES,
    SLOT_CONDITION,
    SLOT_OPERATION,
    SLOT_RETURN,
    SLOT_TOTAL_INIT,
)
from engines.challenges.shared.item_code import POSITION_AFTER_LOOP, POSITION_BEFORE_LOOP, POSITION_INSIDE_LOOP
from engines.core.contracts import LocalizedText
from engines.screenplay.lines import line

# Why "Entregar" is locked (shown under the mentor card) --------------------------------
BLOCKER_NOT_TESTED = line(
    pt_br="Teste antes de entregar",
    en="Test before you submit",
    ja="提出の前にテストして",
)
BLOCKER_UNTESTED_EDITS = line(
    pt_br="Você mudou o código: teste de novo",
    en="You changed the code: test again",
    ja="コードを変えたよ：もう一度テスト",
)
BLOCKER_FAILING = line(
    pt_br="Ainda há testes falhando",
    en="Some tests are still failing",
    ja="まだ失敗しているテストがある",
)

# Where a statement sits relative to the `for` (loop slots and the fix challenge's return line)
POSITION_LABELS: dict[str, LocalizedText] = {
    POSITION_BEFORE_LOOP: line(pt_br="antes do for", en="before the for", ja="for の前"),
    POSITION_INSIDE_LOOP: line(pt_br="dentro do for", en="inside the for", ja="for の中"),
    POSITION_AFTER_LOOP: line(pt_br="depois do for", en="after the for", ja="for のあと"),
}

# Loop challenge: slot names and the "entered the if?" column ----------------------------
SLOT_LABELS: dict[str, LocalizedText] = {
    SLOT_TOTAL_INIT: line(pt_br="Onde zera o total", en="Where total starts", ja="total の初期化"),
    SLOT_CONDITION: line(pt_br="Condição do if", en="The if condition", ja="if の条件"),
    SLOT_OPERATION: line(pt_br="Conta no total", en="Total operation", ja="total の計算"),
    SLOT_RETURN: line(pt_br="Onde devolve", en="Where it returns", ja="return の位置"),
}
ENTERED_LABELS: dict[str, LocalizedText] = {
    ENTERED_YES: line(pt_br="sim", en="yes", ja="はい"),
    ENTERED_NO: line(pt_br="não", en="no", ja="いいえ"),
    ENTERED_SKIPPED: line(pt_br="não rodou", en="skipped", ja="未実行"),
}

# Fix challenge: names of the test cases -------------------------------------------------
CASE_LABELS: dict[str, LocalizedText] = {
    CASE_FULL_BACKPACK: line(pt_br="mochila toda", en="full backpack", ja="バッグ全部"),
    CASE_NO_SSR: line(pt_br="mochila sem SSR", en="backpack without SSR", ja="SSRなしのバッグ"),
    CASE_RARE_ONLY: line(pt_br="só itens raros", en="rare items only", ja="レアアイテムだけ"),
    CASE_EMPTY: line(pt_br="mochila vazia", en="empty backpack", ja="空のバッグ"),
}

# Mission Card: the "expected" column and the right answer in words ----------------------
BRIEFING_HEADER_ACTION = line(pt_br="Ação certa", en="Right action", ja="正しいアクション")
BRIEFING_HEADER_ENTERS = line(pt_br="Entra na soma?", en="Counted?", ja="合計に入る？")
FILTER_EXPECTED_SUMMARY = line(
    pt_br="Cada item sai com a ação da coluna da direita, e a espada SSR fica trancada.",
    en="Every item ends with the action in the right-hand column, and the SSR sword stays locked.",
    ja="すべてのアイテムが右の列のアクションになり、SSRの剣はロックされたまま。",
)
LOOP_EXPECTED_TOTAL = line(
    pt_br="`{function}` devolve {total}.",
    en="`{function}` returns {total}.",
    ja="`{function}` は {total} を返す。",
)
FIX_EXPECTED_CASE = line(
    pt_br="`{function}` · {case} → {expected}",
    en="`{function}` · {case} → {expected}",
    ja="`{function}` ・{case} → {expected}",
)

# Chapter end card: short challenge names, replay button and the Mastery tip ------------
CHALLENGE_SHORT_NAMES: dict[str, LocalizedText] = {
    CHALLENGE_ID_CH00: line(pt_br="Filtro de Mochila", en="Backpack Filter", ja="バックパックフィルター"),
    CHALLENGE_ID_LOOP_SUM: line(pt_br="Quanto Rende a Venda?", en="How Much Does It Sell For?", ja="売ればいくら？"),
    CHALLENGE_ID_FIX_FUNCTIONS: line(pt_br="O Código das 3 da Manhã", en="The 3 A.M. Code", ja="深夜3時のコード"),
}
REPLAY_CHALLENGE = line(pt_br="► Rejogar: {name}", en="► Replay: {name}", ja="► 再挑戦：{name}")
CHAPTER_TIP_ALL_S = line(
    pt_br="Capítulo inteiro em Rank S! Selo SSR garantido no Caderno.",
    en="The whole chapter at Rank S! SSR Seal unlocked in your Notebook.",
    ja="チャプター全部がSランク！ノートにSSRスタンプを獲得しました。",
)
CHAPTER_TIP_ALMOST_S = line(
    pt_br="Ótima lógica no capítulo! Leve os desafios que faltam ao Rank S para ganhar o ★ SELO SSR.",
    en="Great logic this chapter! Bring the remaining challenges to Rank S to earn the ★ SSR SEAL.",
    ja="ナイスロジック！残りの課題もSランクにすると ★ SSRスタンプを獲得できます。",
)
CHAPTER_TIP_WITH_AFFINITY = line(
    pt_br="Capítulo concluído! Rejogue sem a cola final para subir de Rank e ganhar +{points} de afinidade.",
    en="Chapter complete! Replay without the final hint to raise your Rank and earn +{points} affinity.",
    ja="チャプタークリア！最終ヒントなしで再挑戦するとランクアップ＆好感度 +{points}。",
)
CHAPTER_TIP_RANK_ONLY = line(
    pt_br="Capítulo concluído! Rejogue sem a cola final para subir de Rank.",
    en="Chapter complete! Replay without the final hint to raise your Rank.",
    ja="チャプタークリア！最終ヒントなしで再挑戦するとランクアップします。",
)
