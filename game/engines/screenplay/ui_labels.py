"""Short UI labels of the challenge screens: the screenplay's words that are not a mentor line.

Why the Complete button is locked, "inside the for", test case names...
Every player-facing word of a challenge lives in `screenplay/`; rules and Sessions only
hold the ids these tables are keyed by.
"""

from engines.challenges.active_player.rules import CASE_ONE_MATCH, CASE_PHOTO, CASE_VETERAN
from engines.challenges.active_player.rules import CASE_YESTERDAY as CASE_PLAYED_YESTERDAY
from engines.challenges.backpack_filter.content import CHALLENGE_ID_CH00
from engines.challenges.call_mother.rules import CASE_INNOCENT as CASE_CALL_MOTHER_INNOCENT
from engines.challenges.call_mother.rules import CASE_NIGHT as CASE_CALL_MOTHER_NIGHT
from engines.challenges.call_mother.rules import CASE_SPACES as CASE_CALL_MOTHER_SPACES
from engines.challenges.champion.rules import CASE_MONDAY
from engines.challenges.champion.rules import CASE_TODAY as CASE_RANKING_TODAY
from engines.challenges.champion.rules import CASE_YESTERDAY as CASE_RANKING_YESTERDAY
from engines.challenges.collect_ids.rules import CASE_FRIDAY
from engines.challenges.collect_ids.rules import CASE_TODAY as CASE_IDS_TODAY
from engines.challenges.collect_ids.rules import CASE_YESTERDAY as CASE_IDS_YESTERDAY
from engines.challenges.count_countries.rules import CASE_HANDFUL, CASE_ISLAND, CASE_ONE_EACH
from engines.challenges.first_assert.rules import CASE_COUNTS_EVERYONE, CASE_RIGHT, CASE_SKIPS_ONE_MATCH
from engines.challenges.first_function.rules import CASE_SERVER_1, CASE_SERVER_4, CASE_SERVER_7
from engines.challenges.fix_functions.content import CHALLENGE_ID_FIX_FUNCTIONS
from engines.challenges.fix_functions.rules import CASE_EMPTY, CASE_FULL_BACKPACK, CASE_NO_SSR, CASE_RARE_ONLY
from engines.challenges.goal_check.rules import CASE_ABOVE, CASE_EXACT
from engines.challenges.goal_check.rules import CASE_TODAY as CASE_GOAL_TODAY
from engines.challenges.greeting_label.rules import CASE_OTHER, CASE_PLAYER
from engines.challenges.hourly_total.rules import CASE_LATE_NIGHT, CASE_THREE_HOURS, CASE_TWO_HOURS
from engines.challenges.import_hour.rules import CASE_JAPAN as CASE_FILE_JAPAN
from engines.challenges.import_hour.rules import CASE_SUMMER as CASE_FILE_SUMMER
from engines.challenges.import_hour.rules import CASE_TODAY as CASE_FILE_TODAY
from engines.challenges.loop_sum.content import CHALLENGE_ID_LOOP_SUM
from engines.challenges.loop_sum.rules import (
    ENTERED_NO,
    ENTERED_SKIPPED,
    ENTERED_YES,
)
from engines.challenges.match_ids.rules import CASE_BRAZIL, CASE_JAPAN, CASE_TUVALU
from engines.challenges.missing_level.rules import CASE_BLANK as CASE_LEVEL_BLANK
from engines.challenges.missing_level.rules import CASE_COMPLETE as CASE_LEVEL_COMPLETE
from engines.challenges.missing_level.rules import CASE_MISSING as CASE_LEVEL_MISSING
from engines.challenges.party_list.rules import CASE_EVERYONE, CASE_FIVE_ACCOUNTS, CASE_NOBODY
from engines.challenges.player_answers.rules import CASE_FAITHFUL as CASE_PLAYER_ANSWERS_FAITHFUL
from engines.challenges.player_answers.rules import CASE_MIXED as CASE_PLAYER_ANSWERS_MIXED
from engines.challenges.player_answers.rules import CASE_ONE_DAY as CASE_PLAYER_ANSWERS_ONE_DAY
from engines.challenges.player_card.rules import CASE_KIKO, CASE_TWIN, CASE_ZECA
from engines.challenges.player_mould.rules import CASE_ANA as CASE_PLAYER_MOULD_ANA
from engines.challenges.player_mould.rules import CASE_KING as CASE_PLAYER_MOULD_KING
from engines.challenges.player_mould.rules import CASE_ZECA as CASE_PLAYER_MOULD_ZECA
from engines.challenges.player_stack.rules import CASE_RANKING, CASE_TERRACE, CASE_TWINS
from engines.challenges.player_status.rules import CASE_EIGHT_DAYS, CASE_ONE_WEEK, CASE_THIRTY_DAYS, CASE_TWO_DAYS
from engines.challenges.player_status.rules import CASE_TODAY as CASE_LOGIN_TODAY
from engines.challenges.podium.rules import CASE_FIVE, CASE_FOUR, CASE_THREE
from engines.challenges.read_csv.rules import CASE_BAKERY, CASE_KING
from engines.challenges.read_csv.rules import CASE_ZECA as CASE_ROW_ZECA
from engines.challenges.read_hour.rules import CASE_PERU as CASE_CARD_PERU
from engines.challenges.read_hour.rules import CASE_TUVALU as CASE_CARD_TUVALU
from engines.challenges.read_hour.rules import CASE_ZECA as CASE_CARD_ZECA
from engines.challenges.same_second.rules import CASE_ONE_NIGHT as CASE_SAME_SECOND_ONE_NIGHT
from engines.challenges.same_second.rules import CASE_PEOPLE as CASE_SAME_SECOND_PEOPLE
from engines.challenges.same_second.rules import CASE_TWO_NIGHTS as CASE_SAME_SECOND_TWO_NIGHTS
from engines.challenges.shared.crooked_names import CASE_BIA, CASE_BREAD_KING, CASE_LUNA
from engines.challenges.shared.item_code import POSITION_AFTER_LOOP, POSITION_BEFORE_LOOP, POSITION_INSIDE_LOOP
from engines.challenges.skip_blank.rules import CASE_COMPLETE as CASE_SKIP_COMPLETE
from engines.challenges.skip_blank.rules import CASE_ONE_BLANK, CASE_SURPRISE, CASE_TWO_BLANKS
from engines.challenges.sort_cards.rules import CASE_ALL_EQUAL, CASE_NO_TIE
from engines.challenges.sort_cards.rules import CASE_TIE as CASE_CARDS_TIE
from engines.challenges.sort_points.rules import CASE_MIXED, CASE_READY
from engines.challenges.sort_points.rules import CASE_TIE as CASE_POINTS_TIE
from engines.challenges.stop_report.rules import CASE_MATCH as CASE_STOP_REPORT_MATCH
from engines.challenges.stop_report.rules import CASE_MISSING as CASE_STOP_REPORT_MISSING
from engines.challenges.stop_report.rules import CASE_TOO_MANY as CASE_STOP_REPORT_TOO_MANY
from engines.challenges.suspect_account.rules import CASE_INNOCENT as CASE_SUSPECT_ACCOUNT_INNOCENT
from engines.challenges.suspect_account.rules import CASE_NIGHT as CASE_SUSPECT_ACCOUNT_NIGHT
from engines.challenges.suspect_account.rules import CASE_OTHER_NIGHT as CASE_SUSPECT_ACCOUNT_OTHER_NIGHT
from engines.challenges.total_gems.rules import CASE_ONE_SALE, CASE_TODAY, CASE_YESTERDAY
from engines.challenges.unique_ids.rules import CASE_MANY, CASE_NO_REPEAT, CASE_TWICE
from engines.challenges.weekly_report.rules import CASE_SERVER_1 as CASE_WEEKLY_SERVER_1
from engines.challenges.weekly_report.rules import CASE_SERVER_2 as CASE_WEEKLY_SERVER_2
from engines.challenges.weekly_report.rules import CASE_SERVER_7 as CASE_WEEKLY_SERVER_7
from engines.challenges.welcome_message.rules import ACCOUNTS
from engines.challenges.who_came_back.rules import CASE_EVERYONE as CASE_LOG_EVERYONE
from engines.challenges.who_came_back.rules import CASE_MIXED as CASE_LOG_MIXED
from engines.challenges.who_came_back.rules import CASE_NOBODY as CASE_LOG_NOBODY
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
BLOCKER_OTHER_WAY = line(
    pt_br="O resultado está certo; falta fazer do jeito pedido",
    en="The result is right; now do it the way you were asked",
    ja="結果は正しい：あとは頼まれた書き方で",
)

# Where a statement sits relative to the `for` (loop slots and the fix challenge's return line)
POSITION_LABELS: dict[str, LocalizedText] = {
    POSITION_BEFORE_LOOP: line(pt_br="antes do for", en="before the for", ja="for の前"),
    POSITION_INSIDE_LOOP: line(pt_br="dentro do for", en="inside the for", ja="for の中"),
    POSITION_AFTER_LOOP: line(pt_br="depois do for", en="after the for", ja="for のあと"),
}

# Loop challenge: the "entered the if?" column ----------------------------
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

# Greeting challenge: names of the two tests ------------------------------------------------
GREETING_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_PLAYER: line(pt_br="seu nome", en="your name", ja="自分の名前"),
    CASE_OTHER: line(pt_br="outro nome", en="another name", ja="別の名前"),
}

# Welcome challenge: each test is one account ------------------------------------------------
WELCOME_CASE_LABELS: dict[str, LocalizedText] = {
    name: line(pt_br=f"conta {name}", en=f"to {name}", ja=f"{name} 宛") for name in ACCOUNTS
}

# Clean-name and read-the-error challenges: the three crooked names of the forum ----------------
CROOKED_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_LUNA: line(pt_br="conta Luna", en="to Luna", ja="Luna 宛"),
    CASE_BREAD_KING: line(pt_br="conta Pão", en="to Pao", ja="Pao 宛"),
    CASE_BIA: line(pt_br="conta Bia", en="to Bia", ja="Bia 宛"),
}

# Total-gems and goal challenges: the days under test ----------------------------------------
SALES_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_TODAY: line(pt_br="hoje", en="today", ja="今日"),
    CASE_YESTERDAY: line(pt_br="ontem", en="yesterday", ja="昨日"),
    CASE_ONE_SALE: line(pt_br="dia parado", en="slow day", ja="ひまな日"),
}
GOAL_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_GOAL_TODAY: line(pt_br="hoje", en="today", ja="今日"),
    CASE_EXACT: line(pt_br="meta exata", en="exact goal", ja="目標ぴったり"),
    CASE_ABOVE: line(pt_br="acima dela", en="above it", ja="目標より上"),
}

# Player-status and active-player challenges: the accounts under test ------------------------
STATUS_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_TWO_DAYS: line(pt_br="você · 2 dias", en="you · 2 days", ja="あなた・2日"),
    CASE_LOGIN_TODAY: line(pt_br="entrou hoje", en="today", ja="今日来た"),
    CASE_ONE_WEEK: line(pt_br="7 dias fora", en="7 days", ja="7日ぶり"),
    CASE_EIGHT_DAYS: line(pt_br="8 dias fora", en="8 days", ja="8日ぶり"),
    CASE_THIRTY_DAYS: line(pt_br="30 dias fora", en="30 days", ja="30日ぶり"),
}
ACTIVE_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_PHOTO: line(pt_br="só a foto", en="just a photo", ja="写真だけ"),
    CASE_ONE_MATCH: line(pt_br="1 partida", en="1 match", ja="1試合"),
    CASE_PLAYED_YESTERDAY: line(pt_br="jogou ontem", en="yesterday", ja="昨日遊んだ"),
    CASE_VETERAN: line(pt_br="veterano", en="veteran", ja="ベテラン"),
}
# Champion and podium challenges: the lists under test ------------------------------------
CHAMPION_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_RANKING_TODAY: line(pt_br="hoje", en="today", ja="今日"),
    CASE_RANKING_YESTERDAY: line(pt_br="ontem", en="yesterday", ja="昨日"),
    CASE_MONDAY: line(pt_br="segunda", en="Monday", ja="月曜日"),
}
PODIUM_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_FIVE: line(pt_br="lista de 5", en="list of 5", ja="5人の日"),
    CASE_FOUR: line(pt_br="lista de 4", en="list of 4", ja="4人の日"),
    CASE_THREE: line(pt_br="lista de 3", en="list of 3", ja="3人の日"),
}
# Hourly-total and party-list challenges: the lists under test ----------------------------
HOURLY_TOTAL_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_THREE_HOURS: line(pt_br="3 horas", en="3 hours", ja="3時間"),
    CASE_TWO_HOURS: line(pt_br="2 horas", en="2 hours", ja="2時間"),
    CASE_LATE_NIGHT: line(pt_br="madrugada", en="late night", ja="真夜中"),
}
PARTY_LIST_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_FIVE_ACCOUNTS: line(pt_br="5 contas", en="5 accounts", ja="5アカウント"),
    CASE_EVERYONE: line(pt_br="todos", en="everyone", ja="全員"),
    CASE_NOBODY: line(pt_br="ninguém", en="nobody", ja="だれも"),
}
# Player-card and player-stack challenges: the cards under test ---------------------------
PLAYER_CARD_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_KIKO: line(pt_br="ficha do Kiko", en="Kiko's card", ja="Kikoのカード"),
    CASE_ZECA: line(pt_br="ficha do Zeca", en="Zeca's card", ja="Zecaのカード"),
    CASE_TWIN: line(pt_br="gêmea", en="twin", ja="ふたご"),
}
PLAYER_STACK_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_TERRACE: line(pt_br="terraço", en="rooftop", ja="屋上"),
    CASE_TWINS: line(pt_br="gêmeas", en="twins", ja="ふたご"),
    CASE_RANKING: line(pt_br="ranking", en="ranking stack", ja="ランキングの山"),
}
FIRST_FUNCTION_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_SERVER_4: line(pt_br="servidor 4", en="server 4", ja="サーバー4"),
    CASE_SERVER_1: line(pt_br="servidor 1", en="server 1", ja="サーバー1"),
    CASE_SERVER_7: line(pt_br="servidor 7", en="server 7", ja="サーバー7"),
}
FUNCTION_RESULT_CASE_LABELS = FIRST_FUNCTION_CASE_LABELS
FIRST_ASSERT_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_RIGHT: line(pt_br="certa", en="right", ja="正しい"),
    CASE_COUNTS_EVERYONE: line(pt_br="quebrada 1", en="broken 1", ja="故障1"),
    CASE_SKIPS_ONE_MATCH: line(pt_br="quebrada 2", en="broken 2", ja="故障2"),
}
SKIP_BLANK_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_ONE_BLANK: line(pt_br="1 em branco", en="1 blank", ja="空っぽ1枚"),
    CASE_SKIP_COMPLETE: line(pt_br="completas", en="complete", ja="全部あり"),
    CASE_TWO_BLANKS: line(pt_br="2 em branco", en="2 blank", ja="空っぽ2枚"),
    CASE_SURPRISE: line(pt_br="surpresa", en="surprise", ja="想定外"),
}
MISSING_LEVEL_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_LEVEL_MISSING: line(pt_br="falta 1", en="1 missing", ja="1人なし"),
    CASE_LEVEL_COMPLETE: line(pt_br="completas", en="complete", ja="全部あり"),
    CASE_LEVEL_BLANK: line(pt_br="em branco", en="blank", ja="空っぽ"),
}
SORT_POINTS_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_MIXED: line(pt_br="misturada", en="mixed", ja="ばらばら"),
    CASE_POINTS_TIE: line(pt_br="empate", en="tie", ja="同点あり"),
    CASE_READY: line(pt_br="já pronta", en="ready", ja="もう順番"),
}
SORT_CARDS_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_CARDS_TIE: line(pt_br="empate", en="tie", ja="同点あり"),
    CASE_NO_TIE: line(pt_br="sem empate", en="no tie", ja="同点なし"),
    CASE_ALL_EQUAL: line(pt_br="tudo igual", en="all equal", ja="全員同じ"),
}
COLLECT_IDS_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_IDS_TODAY: line(pt_br="hoje", en="today", ja="今日"),
    CASE_IDS_YESTERDAY: line(pt_br="ontem", en="yesterday", ja="昨日"),
    CASE_FRIDAY: line(pt_br="sexta", en="Friday", ja="金曜"),
}
UNIQUE_IDS_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_TWICE: line(pt_br="um repetido", en="one repeat", ja="1人が2回"),
    CASE_MANY: line(pt_br="vários", en="many", ja="何回も"),
    CASE_NO_REPEAT: line(pt_br="sem repetir", en="no repeat", ja="重複なし"),
}
COUNT_COUNTRIES_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_HANDFUL: line(pt_br="um punhado", en="a handful", ja="ひとつかみ"),
    CASE_ISLAND: line(pt_br="a ilha", en="the island", ja="島"),
    CASE_ONE_EACH: line(pt_br="um de cada", en="one each", ja="1人ずつ"),
}
MATCH_IDS_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_BRAZIL: line(pt_br="Brasil", en="Brazil", ja="ブラジル"),
    CASE_JAPAN: line(pt_br="Japão", en="Japan", ja="日本"),
    CASE_TUVALU: line(pt_br="Tuvalu, a ilha", en="Tuvalu island", ja="ツバル（島）"),
}
PLAYER_MOULD_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_PLAYER_MOULD_ANA: line(pt_br="a Ana", en="Ana", ja="アナ"),
    CASE_PLAYER_MOULD_ZECA: line(pt_br="o Zeca", en="Zeca", ja="ゼカ"),
    CASE_PLAYER_MOULD_KING: line(pt_br="o Rei", en="the King", ja="王さま"),
}
PLAYER_ANSWERS_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_PLAYER_ANSWERS_MIXED: line(pt_br="uma não voltou", en="one is missing", ja="1人来ない"),
    CASE_PLAYER_ANSWERS_ONE_DAY: line(pt_br="só um dia", en="one day only", ja="1日だけ"),
    CASE_PLAYER_ANSWERS_FAITHFUL: line(pt_br="todas voltaram", en="all came back", ja="全員戻った"),
}
SUSPECT_ACCOUNT_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_SUSPECT_ACCOUNT_NIGHT: line(pt_br="conta x7", en="account x7", ja="アカウントx7"),
    CASE_SUSPECT_ACCOUNT_OTHER_NIGHT: line(pt_br="conta q2", en="account q2", ja="アカウントq2"),
    CASE_SUSPECT_ACCOUNT_INNOCENT: line(pt_br="a Ana", en="Ana", ja="アナ"),
}
CALL_MOTHER_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_CALL_MOTHER_NIGHT: line(pt_br="conta x7", en="account x7", ja="アカウントx7"),
    CASE_CALL_MOTHER_SPACES: line(pt_br="com espaço", en="with spaces", ja="空白つき"),
    CASE_CALL_MOTHER_INNOCENT: line(pt_br="a Ana", en="Ana", ja="アナ"),
}
STOP_REPORT_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_STOP_REPORT_TOO_MANY: line(pt_br="sobraram 340", en="340 too many", ja="340多い"),
    CASE_STOP_REPORT_MATCH: line(pt_br="bateu", en="they match", ja="合う"),
    CASE_STOP_REPORT_MISSING: line(pt_br="faltaram 12", en="12 missing", ja="12足りない"),
}
SAME_SECOND_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_SAME_SECOND_ONE_NIGHT: line(pt_br="uma madrugada", en="one night", ja="一晩"),
    CASE_SAME_SECOND_TWO_NIGHTS: line(pt_br="duas horas", en="two times", ja="2つの時刻"),
    CASE_SAME_SECOND_PEOPLE: line(pt_br="só gente", en="only people", ja="人間だけ"),
}
READ_CSV_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_KING: line(pt_br="o Rei", en="the King", ja="王さま"),
    CASE_ROW_ZECA: line(pt_br="o Zeca", en="Zeca", ja="ゼカ"),
    CASE_BAKERY: line(pt_br="a padaria", en="the bakery", ja="パン屋"),
}
WHO_CAME_BACK_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_LOG_MIXED: line(pt_br="um voltou", en="one came back", ja="1人戻った"),
    CASE_LOG_NOBODY: line(pt_br="nenhum", en="nobody", ja="0人"),
    CASE_LOG_EVERYONE: line(pt_br="todos", en="everyone", ja="全員"),
}
IMPORT_HOUR_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_FILE_TODAY: line(pt_br="hoje", en="today", ja="今日"),
    CASE_FILE_SUMMER: line(pt_br="no verão", en="in summer", ja="夏時間"),
    CASE_FILE_JAPAN: line(pt_br="Japão", en="Japan", ja="日本"),
}
READ_HOUR_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_CARD_TUVALU: line(pt_br="uma da ilha", en="island card", ja="島の1人"),
    CASE_CARD_PERU: line(pt_br="uma do Peru", en="Peru card", ja="ペルーの1人"),
    CASE_CARD_ZECA: line(pt_br="a do Zeca", en="Zeca's card", ja="ゼカ"),
}
WEEKLY_REPORT_CASE_LABELS: dict[str, LocalizedText] = {
    CASE_WEEKLY_SERVER_1: line(pt_br="servidor 1", en="server 1", ja="サーバー1"),
    CASE_WEEKLY_SERVER_2: line(pt_br="servidor 2", en="server 2", ja="サーバー2"),
    CASE_WEEKLY_SERVER_7: line(pt_br="servidor 7", en="server 7", ja="サーバー7"),
}
# Block picker: a line that starts blank shows this instead of nothing.
BLANK_LINE_LABEL = line(pt_br="(em branco)", en="(blank)", ja="（空白）")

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
YOUR_NAME = line(pt_br="(seu nome)", en="(your name)", ja="（自分の名前）")
GREETING_EXPECTED = line(
    pt_br="A tela mostra: {greeting}. E continua certo com outro nome guardado.",
    en="The screen shows: {greeting}. And it stays right with another name stored.",
    ja="画面の表示：{greeting}。別の名前をしまっても正しく動く。",
)
WELCOME_EXPECTED = line(
    pt_br="A mesma linha recebe 3 contas de teste, e cada mensagem sai com o nome da conta.",
    en="The same line gets 3 test accounts, and each message comes out with that account's name.",
    ja="同じ1行に3つのテストアカウント。それぞれのメッセージに、そのアカウントの名前が出る。",
)
CLEAN_NAME_EXPECTED = line(
    pt_br="Os 3 nomes saem sem espaço sobrando nas pontas e em letra minúscula.",
    en="The 3 names come out with no extra spaces around them and in lowercase.",
    ja="3つの名前が、前後の余分なスペースなし、すべて小文字で出る。",
)
READ_ERROR_EXPECTED = line(
    pt_br="O arquivo roda até o fim, sem erro, e as 3 mensagens saem com o nome limpo.",
    en="The file runs to the end with no error, and the 3 messages come out with a clean name.",
    ja="ファイルがエラーなしで最後まで動き、3つのメッセージにきれいな名前が出る。",
)
TOTAL_GEMS_EXPECTED = line(
    pt_br="Hoje: 300 + 50 = 350. A mesma linha também soma certo as vendas de outros 2 dias.",
    en="Today: 300 + 50 = 350. The same line also adds the sales of 2 other days correctly.",
    ja="今日は 300 + 50 = 350。同じ1行で、ほかの2日分の売上も正しく足せる。",
)
GOAL_CHECK_EXPECTED = line(
    pt_br="`True` se o total chegou à meta, `False` se não chegou. Meta exata conta como batida.",
    en="`True` if the total reached the goal, `False` if it did not. Hitting it exactly counts.",
    ja="合計が目標に届けば `True`、届かなければ `False`。ぴったりでも達成。",
)
PLAYER_STATUS_EXPECTED = line(
    pt_br="Até 1 dia fora: `ACTIVE`. De 2 a 7: `RESTING`. A partir de 8: `LOST`.",
    en="Up to 1 day away: `ACTIVE`. From 2 to 7: `RESTING`. From 8 on: `LOST`.",
    ja="1日までは `ACTIVE`。2日から7日は `RESTING`。8日からは `LOST`。",
)
ACTIVE_PLAYER_EXPECTED = line(
    pt_br="`True` só para quem entrou há até 1 dia e jogou pelo menos 1 partida.",
    en="`True` only for a login up to 1 day ago and at least 1 match.",
    ja="1日以内にログインして、1試合以上遊んだ人だけ `True`。",
)
CHAMPION_EXPECTED = line(
    pt_br="O primeiro nome da lista, em qualquer dia: `1st place: CometaRuim`.",
    en="The first name on the list, on any day: `1st place: CometaRuim`.",
    ja="どの日でも、リストの最初の名前。`1st place: CometaRuim`。",
)
PODIUM_EXPECTED = line(
    pt_br="Os 3 primeiros da lista, em ordem, seja ela de 3, 4 ou 5 pessoas.",
    en="The first 3 on the list, in order, whether it has 3, 4 or 5 people.",
    ja="リストが3人でも4人でも5人でも、最初の3人を順番どおりに。",
)
HOURLY_TOTAL_EXPECTED = line(
    pt_br="A soma de todas as horas da lista. Com 30, 20 e 45, `total = 95`.",
    en="The sum of every hour on the list. With 30, 20 and 45, `total = 95`.",
    ja="リストの全部の時間の合計。30と20と45なら `total = 95`。",
)
PARTY_LIST_EXPECTED = line(
    pt_br="Quantas contas jogaram e a lista delas, sem nenhum 0: `3 played: [3, 12, 1]`.",
    en="How many accounts played and their list, with no 0: `3 played: [3, 12, 1]`.",
    ja="遊んだアカウントの数と、0のないリスト。`3 played: [3, 12, 1]`。",
)
PLAYER_CARD_EXPECTED = line(
    pt_br="As partidas de cada ficha, lidas pela etiqueta: `Kiko: level 14, 3 matches`.",
    en="The matches of each card, read by their label: `Kiko: level 14, 3 matches`.",
    ja="それぞれのカードの試合数を、ラベルで読む。`Kiko: level 14, 3 matches`。",
)
PLAYER_STACK_EXPECTED = line(
    pt_br="A soma das partidas de todas as fichas da pilha. No terraço, `3 players | matches: 44`.",
    en="The sum of the matches on every card in the stack. On the rooftop, `3 players | matches: 44`.",
    ja="山の全部のカードの試合数の合計。屋上の山なら `3 players | matches: 44`。",
)
FIRST_FUNCTION_EXPECTED = line(
    pt_br="A mesma função conta quem jogou em cada servidor: no servidor 4, `active: 2`.",
    en="The same function counts who played on each server: on server 4, `active: 2`.",
    ja="同じ関数が、サーバーごとに遊んだ人を数える。サーバー4なら `active: 2`。",
)
FUNCTION_RESULT_EXPECTED = line(
    pt_br="A contagem que a função devolve, guardada do lado de fora: no servidor 4, `active = 2`.",
    en="The count the function gives back, stored on the outside: on server 4, `active = 2`.",
    ja="関数が返す人数を外側で受け取る。サーバー4なら `active = 2`。",
)
FIRST_ASSERT_EXPECTED = line(
    pt_br="A função certa passa: `1 passed`. As duas quebradas param no teste: `AssertionError`.",
    en="The right function passes: `1 passed`. The two broken ones stop at the test: `AssertionError`.",
    ja="正しい関数は通る：`1 passed`。こわれた2つはテストで止まる：`AssertionError`。",
)
SKIP_BLANK_EXPECTED = line(
    pt_br="Quantos jogaram e quantas fichas pulou: `2 skipped: 1`. A ficha surpresa para o arquivo: `KeyError`.",
    en="How many played and how many cards were skipped: `2 skipped: 1`. The surprise card stops the file: `KeyError`.",
    ja="遊んだ人数と、とばした枚数：`2 skipped: 1`。想定外のカードでは止まる：`KeyError`。",
)
MISSING_LEVEL_EXPECTED = line(
    pt_br="O nível de cada ficha, e `no level` para quem não tem: `['12', 'no level', '41']`.",
    en="The level of each card, and `no level` for those without one: `['12', 'no level', '41']`.",
    ja="それぞれのレベル。ない人は `no level`：`['12', 'no level', '41']`。",
)
SORT_POINTS_EXPECTED = line(
    pt_br="Os pontos do maior para o menor: `[9120, 8450, 40, 3]`.",
    en="The points from biggest to smallest: `[9120, 8450, 40, 3]`.",
    ja="点が大きい順：`[9120, 8450, 40, 3]`。",
)
SORT_CARDS_EXPECTED = line(
    pt_br="Um código por linha, de quem tem mais pontos para quem tem menos. No empate, o `P12` chegou antes do `P40`.",
    en="One code per line, from most points to fewest. In the tie, `P12` arrived before `P40`.",
    ja="点の多い順に、1行に1つのコード。同点では、`P12` が `P40` より先に来ていた。",
)
COLLECT_IDS_EXPECTED = line(
    pt_br="Um id por ficha, na mesma ordem: `['P12', 'P31', 'P12', 'P04']`.",
    en="One id per card, in the same order: `['P12', 'P31', 'P12', 'P04']`.",
    ja="カード1枚に `id` が1つ、同じ順番：`['P12', 'P31', 'P12', 'P04']`。",
)
UNIQUE_IDS_EXPECTED = line(
    pt_br="Cada id uma vez só: `['P04', 'P12', 'P31']`.",
    en="Each id only once: `['P04', 'P12', 'P31']`.",
    ja="どの `id` も1回だけ：`['P04', 'P12', 'P31']`。",
)
COUNT_COUNTRIES_EXPECTED = line(
    pt_br="O total de cada país: `{'Brazil': 3, 'Tuvalu': 1}`.",
    en="The total of each country: `{'Brazil': 3, 'Tuvalu': 1}`.",
    ja="国ごとの合計：`{'Brazil': 3, 'Tuvalu': 1}`。",
)
MATCH_IDS_EXPECTED = line(
    pt_br="Quantos jogaram, de quantos moram lá, e os ids: `2 of 3: ['P12', 'P31']`.",
    en="How many played, out of how many live there, and the ids: `2 of 3: ['P12', 'P31']`.",
    ja="その国の何人中、何人が遊んだかと、その `id`：`2 of 3: ['P12', 'P31']`。",
)
PLAYER_MOULD_EXPECTED = line(
    pt_br="Nome, nível e país de cada ficha: `Ana, 12, Peru`.",
    en="Each card's name, level and country: `Ana, 12, Peru`.",
    ja="カードごとの名前、レベル、国：`Ana, 12, Peru`。",
)
PLAYER_ANSWERS_EXPECTED = line(
    pt_br="Uma resposta por ficha: `[True, False, True]`.",
    en="One answer per card: `[True, False, True]`.",
    ja="カードごとに答えが1つ：`[True, False, True]`。",
)
SUSPECT_ACCOUNT_EXPECTED = line(
    pt_br="Nome, se voltou e o motivo: `x7: False, no level`.",
    en="Name, whether it came back and the reason: `x7: False, no level`.",
    ja="名前、戻ったか、理由：`x7: False, no level`。",
)
CALL_MOTHER_EXPECTED = line(
    pt_br="A ficha completa, com o nome limpo: `q2: False, no level`.",
    en="The complete card, with a clean name: `q2: False, no level`.",
    ja="名前がきれいな、完成したカード：`q2: False, no level`。",
)
STOP_REPORT_EXPECTED = line(
    pt_br="Total certo sai. Total errado para, com um recado.",
    en="The right total goes out. The wrong one stops, with a message.",
    ja="正しい合計は出る。間違った合計は、メッセージを出して止まる。",
)
SAME_SECOND_EXPECTED = line(
    pt_br="Suspeitas por segundo: `{'3:07:07': 2}`.",
    en="Suspects per second: `{'3:07:07': 2}`.",
    ja="1秒ごとの、あやしいアカウント：`{'3:07:07': 2}`。",
)
READ_CSV_EXPECTED = line(
    pt_br="O nome inteiro e o país: `Rei, o Breve: Portugal`.",
    en="The whole name and the country: `Rei, o Breve: Portugal`.",
    ja="切れていない名前と、国：`Rei, o Breve: Portugal`。",
)
WHO_CAME_BACK_EXPECTED = line(
    pt_br="Os ids de quem jogou mais de 1 dia: `came back: [7]`.",
    en="The ids of those who played more than 1 day: `came back: [7]`.",
    ja="1日より多く遊んだ人のid：`came back: [7]`。",
)
IMPORT_HOUR_EXPECTED = line(
    pt_br="A hora de lá quando aqui são 3h: `18h over there`. Com o arquivo mudado, a hora nova.",
    en="The hour over there when it's 3 a.m. here: `18h over there`. If the file changes, the new hour.",
    ja="こちらが3時のとき、向こうの時間：`18h over there`。ファイルが変われば、新しい時間。",
)
READ_HOUR_EXPECTED = line(
    pt_br="Só a hora, sem zero na frente: `created at 3h`.",
    en="Only the hour, with no zero in front: `created at 3h`.",
    ja="「時」だけ。前に0はつかない：`created at 3h`。",
)
WEEKLY_REPORT_EXPECTED = line(
    pt_br="Quantos jogaram e os nomes limpos deles: `Active: 2 ['zeca', 'lia']`.",
    en="How many played and their clean names: `Active: 2 ['zeca', 'lia']`.",
    ja="遊んだ人数と、きれいにした名前：`Active: 2 ['zeca', 'lia']`。",
)
# Only code, numbers and labels already localized above: the same in every language.
FIX_EXPECTED_CASE = "{case}: {expected}"
FIX_EXPECTED_FUNCTION = "`{function}` → {cases}"
EXPECTED_CASE_SEPARATOR = " · "

# Mission Card footer: how the rank is earned ------------------------------------------
RANK_RULE_NO_LIMIT = line(
    pt_br="Rank S: sem usar dica. Dica 1 ou 2: Rank A. Dica 3: Rank B.",
    en="Rank S: no hints. Hint 1 or 2: Rank A. Hint 3: Rank B.",
    ja="ヒントなしでSランク。ヒント1か2でA、ヒント3でB。",
)
RANK_RULE_WITH_LIMIT = line(
    pt_br="Rank S: sem usar dica e com até {limit} testes reprovados. Dica 1 ou 2: Rank A. Dica 3: Rank B.",
    en="Rank S: no hints and up to {limit} failed tests. Hint 1 or 2: Rank A. Hint 3: Rank B.",
    ja="ヒントなし、失敗{limit}回までならSランク。ヒント1か2でA、ヒント3でB。",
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
