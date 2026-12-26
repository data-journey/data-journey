"""Roteiro do modo treino (menu "Desafios"): as falas dos desafios extras.

Os extras reaproveitam a tela de um desafio do Cap. 0; aqui ficam só as falas novas.
No Faxina Pré-Evento, `feedback` só traz as reações que mudam (o resto vem do Filtro de Mochila).
"""

from engines.challenges.backpack_filter.rules import ERR_UNMATCHED_ITEM, ERR_WRONG_ACTION
from engines.challenges.loop_sum.rules import (
    ERR_ACCUMULATOR_RESET,
    ERR_COUNTS_INSTEAD_OF_SUM,
    ERR_INVALID_DRAFT,
    ERR_TOTAL_OVERWRITTEN,
    SLOT_CONDITION,
    SLOT_OPERATION,
    SLOT_RETURN,
    SLOT_TOTAL_INIT,
)
from engines.challenges.shared.item_code import ERR_RETURN_INSIDE_LOOP, ERR_SUMS_NON_SR_ITEMS, ERR_SUMS_SOLD_ITEMS
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_ALGO_IF_ELSE, NOTE_LOOP_ACCUMULATOR
from engines.screenplay.chapter_00 import IF_ELSE_EXAMPLE, LOOP_SUM
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Extra — Faxina Pré-Evento (revisão de IF/ELIF/`else` com regra nova). Mentora: Yara.
EVENT_FILTER = ChallengeLines(
    title=line(
        pt_br="Treino: Faxina Pré-Evento",
        en="Training: Pre-Event Cleanup",
        ja="トレーニング：イベント前の大掃除",
    ),
    prompt=line(
        pt_br=(
            "O evento vai usar SR como material, então o filtro de ontem ficou velho.\nResultado certo: SSR → "
            "LOCK_SSR · SR → KEEP · R e C → SELL.\nClique nas linhas com ► para trocar o código, ajuste a ordem "
            "(▲ ▼) e teste."
        ),
        en=(
            "The event will use SR as material, so yesterday's filter is out of date.\nRight result: SSR → LOCK_SSR "
            "· SR → KEEP · R and C → SELL.\nClick the ► lines to swap their code, set the rules' order (▲ ▼) and "
            "test."
        ),
        ja=(
            "イベントでSRを素材に使うから、昨日のフィルターはもう古い。\n正解：SSR → LOCK_SSR ・ SR → KEEP ・ R と C "
            "→ SELL。\n► の行をクリックしてコードを変えて、順番を整えて（▲ ▼）、テストしよう。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="O evento muda a regra: SR agora é material. Filtro velho em produção é bug novo.",
            en="The event changes the rule: SR is material now. An old filter in production is a new bug.",
            ja="イベントでルールが変わったの。SRは素材。古いフィルターを本番に残したら、それは新しいバグよ。",
        ),
        concept=line(
            pt_br=(
                "O mesmo `if` / `elif` / `else` do Filtro de Mochila: a primeira regra verdadeira decide e o `else` "
                "fica no "
                "fim. O que muda é quem entra em cada regra."
            ),
            en=(
                "The same `if` / `elif` / `else` as the Backpack Filter: the first true rule decides and `else` goes "
                "last. "
                "What changes is who falls into each rule."
            ),
            ja=(
                "バックパックフィルターと同じ `if` / `elif` / `else`。最初に当てはまったルールが決まりで、`else` "
                "は一番下。"
                "変わるのは、どのルールに誰が入るか。"
            ),
        ),
        example=IF_ELSE_EXAMPLE,
        controls=line(
            pt_br=(
                "Clique numa linha ► para trocar o código · ▲ ▼ move a regra · ▶ TESTAR REGRAS roda a mochila "
                "inteira · Dica, se travar."
            ),
            en=(
                "Click a ► line to swap its code · ▲ ▼ moves the rule · ▶ TEST RULES runs the whole backpack "
                "· Hint, if you get stuck."
            ),
            ja=(
                "► の行をクリックしてコードを変更 ・ ▲ ▼ でルールを移動 ・ ▶ ルールをテスト でバッグ全体を実行 ・ "
                "困ったらヒント。"
            ),
        ),
        note_id=NOTE_ALGO_IF_ELSE,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Deixei o filtro de ontem carregado. Testa primeiro e vê o que não bate com o pedido novo!",
        en="I loaded yesterday's filter. Test it first and see what doesn't match the new request!",
        ja="昨日のフィルターを入れておいたよ。まずテストして、新しい依頼と合わないところを探そう！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="O pedido mudou, então a regra muda junto. Compara o que o código guarda com o que a Yara pediu.",
            en="The request changed, so the rule changes too. Compare what the code keeps with what Yara asked.",
            ja="依頼が変わったらルールも変わる。コードが残すものとヤラの依頼を比べてみて。",
        ),
        2: say(
            MENTOR_YARA,
            pt_br='O topo continua `if rarity == "SSR":` → LOCK_SSR. A regra do meio tem que pegar só o "SR".',
            en='The top is still `if rarity == "SSR":` → LOCK_SSR. The middle rule must catch only "SR".',
            ja='一番上は `if rarity == "SSR":` → LOCK_SSR のまま。真ん中のルールは "SR" だけを拾うこと。',
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola! Deixa as linhas assim:\n"
                '`if rarity == "SSR":`\n'
                '`    return "LOCK_SSR"`\n'
                '`elif rarity == "SR":`\n'
                '`    return "KEEP"`\n'
                '`else:`\n'
                '`    return "SELL"`'
            ),
            en=(
                "Cheat sheet! Set the lines like this:\n"
                '`if rarity == "SSR":`\n'
                '`    return "LOCK_SSR"`\n'
                '`elif rarity == "SR":`\n'
                '`    return "KEEP"`\n'
                '`else:`\n'
                '`    return "SELL"`'
            ),
            ja=(
                "カンペ！この形にして：\n"
                '`if rarity == "SSR":`\n'
                '`    return "LOCK_SSR"`\n'
                '`elif rarity == "SR":`\n'
                '`    return "KEEP"`\n'
                '`else:`\n'
                '`    return "SELL"`'
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="Antes de mexer, relê o pedido novo: só o SR fica. O R agora vai pra venda.",
            en="Before touching anything, reread the new request: only SR stays. R is now for sale.",
            ja="まず新しい依頼を読み直して。残すのはSRだけ。Rも売る側になったよ。",
        ),
        step(
            pt_br='O SSR continua intocável: `if rarity == "SSR":` → LOCK_SSR, no topo.',
            en='The SSR is still untouchable: `if rarity == "SSR":` → LOCK_SSR, at the top.',
            ja='SSRは今も守る：一番上に `if rarity == "SSR":` → LOCK_SSR。',
        ),
        step(
            pt_br='A regra velha `in ("R", "SR")` guarda o R. Troca por `rarity == "SR"` → KEEP.',
            en='The old rule `in ("R", "SR")` keeps the R. Swap it for `rarity == "SR"` → KEEP.',
            ja='古い `in ("R", "SR")` だとRも残る。`rarity == "SR"` → KEEP に変えて。',
        ),
        step(
            pt_br="R e C sobraram juntos: o `else` → SELL pega os dois. Testa!",
            en="R and C are what's left: `else` → SELL catches both. Test it!",
            ja="残りはRとC。`else` → SELL で両方拾える。テストして！",
        ),
    ),
    feedback={
        ERR_WRONG_ACTION: line(
            pt_br="Olha a linha com ✗ FAIL. Regra de hoje: só o SR fica. O R vai pra venda junto com o C.",
            en="Look at the ✗ FAIL row. Today's rule: only SR stays. R gets sold along with C.",
            ja="✗ FAIL の行を見なさい。今日のルールは、残すのはSRだけ。RはCと一緒に売るのよ。",
        ),
        ERR_UNMATCHED_ITEM: line(
            pt_br="Tem item que não bateu em regra nenhuma. Fecha com um `else` no fundo pra ninguém sobrar.",
            en="Some item matched no rule at all. Close with an `else` at the bottom so nothing is left over.",
            ja="どのルールにも合わないアイテムがあるわ。一番下を `else` で締めて、取りこぼしをなくして。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Dois SR guardados pro evento, o resto virou ouro. ...Hmph. Mudou o pedido e você mudou junto.",
            en="Two SR saved for the event, the rest turned into gold. ...Hmph. The request changed and so did you.",
            ja="イベント用にSRが2つ、残りはゴールドに。…ふぅん。依頼が変わったら、ちゃんと合わせたわね。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Passou. Com cola. Da próxima, lê o pedido antes de mexer no código.",
            en="Passed. With the cheat sheet. Next time, read the request before touching the code.",
            ja="合格。カンペ付きでね。次はコードを触る前に依頼を読みなさい。",
        ),
    },
)


# Extra — Quanto Vale o Estoque SR? (revisão do laço com pergunta nova). Mentora: Lia.
SR_STOCK = ChallengeLines(
    title=line(
        pt_br="Treino: Quanto Vale o Estoque SR?",
        en="Training: What's the SR Stock Worth?",
        ja="トレーニング：SR在庫はいくら？",
    ),
    prompt=line(
        pt_br=(
            "O evento precisa saber quanto vale o estoque de material SR da mochila.\nResultado certo: "
            "`sr_stock_value(items)` devolve 1600 (900 + 700).\nA função reaproveita o laço do desafio 2, com vícios "
            "novos: clique nas linhas com ► para trocar o código e teste."
        ),
        en=(
            "The event needs to know what the backpack's SR material stock is worth.\nRight result: "
            "`sr_stock_value(items)` returns 1600 (900 + 700).\nThe function reuses the loop from challenge 2, with "
            "new bad habits: click the ► lines to swap their code and test."
        ),
        ja=(
            "イベント用に、バッグのSR素材の在庫がいくらになるか知りたい。\n正解：`sr_stock_value(items)` が "
            "1600（900 + 700）を返す。\nチャレンジ2のループの使い回しで、新しいクセ付き。► の行を"
            "クリックして直してテストしよう。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Quanto vale nosso estoque de SR pro evento? Reaproveitei meu laço... e meus vícios também.",
            en="What is our SR stock worth for the event? I reused my loop... and my bad habits too.",
            ja="イベント用のSR在庫っていくら？ループを使い回したよ…私のクセも一緒にね。",
        ),
        concept=line(
            pt_br=(
                "O mesmo laço `for` com total do desafio 2: o total começa antes, cresce dentro e sai depois. Só "
                "muda a pergunta do `if`: quem entra na soma agora?"
            ),
            en=(
                "The same `for` loop with a total as challenge 2: the total starts before, grows inside and comes "
                "out after. Only the `if` question changes: who counts now?"
            ),
            ja=(
                "チャレンジ2と同じ、total を使う `for` ループ。前で始めて、中で増やして、後で返す。変わるのは `if` "
                "の問いだけ。今回は誰を合計に入れる？"
            ),
        ),
        example="total = 0\nfor coin in [3, 4]:\n    total += coin\n# total: 0 → 3 → 7\nreturn total",
        controls=line(
            pt_br=(
                "Clique numa linha ► para trocar o código · ▶ TESTAR LAÇO mostra o total item por item · Dica, se "
                "travar."
            ),
            en=(
                "Click a ► line to swap its code · ▶ TEST LOOP shows the total item by item · Hint, if you get "
                "stuck."
            ),
            ja=(
                "► の行をクリックしてコードを変更 ・ ▶ ループをテスト で total をアイテムごとに表示 ・ 困ったらヒント。"
            ),
        ),
        note_id=NOTE_LOOP_ACCUMULATOR,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Reaproveitei o laço do desafio 2... com uns vícios de madrugada. Testa e acompanha o total!",
        en="I reused the loop from challenge 2... with a few late-night habits. Test it and follow the total!",
        ja="チャレンジ2のループを使い回したよ…深夜のクセ付きで。テストして total を追ってみて！",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="É o mesmo laço do desafio 2. Só a pergunta mudou: qual item entra na soma agora?",
            en="It's the same loop as challenge 2. Only the question changed: which item joins the sum now?",
            ja="チャレンジ2と同じループだよ。変わったのは質問だけ。今度はどれを足す？",
        ),
        2: say(
            MENTOR_YARA,
            pt_br='Condição `item["rarity"] == "SR"`, e o `return` fora do laço. O resto você já sabe.',
            en='Condition `item["rarity"] == "SR"`, and `return` outside the loop. You know the rest.',
            ja='条件は `item["rarity"] == "SR"`、`return` はループの外。残りはもう知ってるでしょ。',
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola! `total = 0` antes do `for` · `if item["rarity"] == "SR":` · `total += item["sell_gold"]` · '
                "`return total` depois do `for`."
            ),
            en=(
                'Cheat sheet! `total = 0` before the `for` · `if item["rarity"] == "SR":` · `total += '
                'item["sell_gold"]` · `return total` after the `for`.'
            ),
            ja=(
                'カンペ！`for` の前に `total = 0` ・ `if item["rarity"] == "SR":` ・ `total += item["sell_gold"]` ・ '
                "`for` の後に `return total`"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            SLOT_RETURN,
            pt_br="A pergunta é sobre a mochila inteira, então o `return` só vem DEPOIS do laço.",
            en="The question is about the whole backpack, so `return` only comes AFTER the loop.",
            ja="聞かれてるのはバッグ全体。だから `return` はループのあと。",
        ),
        step(
            SLOT_CONDITION,
            pt_br='Que item entra na conta? Só o material do evento: `item["rarity"] == "SR"`.',
            en='Which item counts? Only the event material: `item["rarity"] == "SR"`.',
            ja='どのアイテムを数える？イベント素材だけ：`item["rarity"] == "SR"`',
        ),
        step(
            SLOT_OPERATION,
            pt_br='Cada SR soma o próprio ouro: `total += item["sell_gold"]`. São dois SR!',
            en='Each SR adds its own gold: `total += item["sell_gold"]`. There are two SR!',
            ja='SRごとに金貨を足す：`total += item["sell_gold"]`。SRは2つあるよ！',
        ),
        step(
            SLOT_TOTAL_INIT,
            pt_br="E o `total = 0` fica antes do `for`, pra soma não zerar a cada volta. Testa!",
            en="And `total = 0` stays before the `for`, so the sum doesn't reset each lap. Test it!",
            ja="`total = 0` は `for` の前。毎回リセットしないようにね。テストして！",
        ),
    ),
    feedback={
        ERR_INVALID_DRAFT: LOOP_SUM.feedback[ERR_INVALID_DRAFT],
        ERR_RETURN_INSIDE_LOOP: line(
            pt_br="Olhou um item e foi embora. O `return` dentro do `for` entrega no primeiro. A mochila tem seis.",
            en="It checked one item and left. `return` inside the `for` hands back on the first. There are six.",
            ja="1個見て終わり。`for` の中の `return` は1個目で返すのよ。バッグには6個あるわ。",
        ),
        ERR_SUMS_SOLD_ITEMS: line(
            pt_br='Ei, isso é o ouro do lixo! O `== "C"` veio do desafio 2. Agora a gente quer o valor dos SR.',
            en="Hey, that's the junk's gold! `== \"C\"` came from challenge 2. Now we want what the SR are worth.",
            ja='それ、ガラクタの金額だよ！`== "C"` はチャレンジ2の名残。今回はSRの価値が知りたいの。',
        ),
        ERR_SUMS_NON_SR_ITEMS: line(
            pt_br='O `!= "SSR"` deixou C e R entrarem também. A soma tem que pegar só os SR.',
            en='`!= "SSR"` let C and R in as well. The sum has to take only the SR.',
            ja='`!= "SSR"` だとCとRも入っちゃう。合計するのはSRだけ。',
        ),
        ERR_ACCUMULATOR_RESET: line(
            pt_br="Deu 0! O `total = 0` dentro do `for` apaga a soma a cada volta. Nem o Moonlight Bow sobrou!",
            en="It's 0! `total = 0` inside the `for` wipes the sum on every lap. Not even the Moonlight Bow survived!",
            ja="0になった！`for` の中の `total = 0` が毎周合計を消してる。ムーンライトボウも残ってないよ！",
        ),
        ERR_TOTAL_OVERWRITTEN: line(
            pt_br="Deu 700 em vez de 1600. O `=` trocou o 900 do arco pelo 700 do grampo. Tem que juntar!",
            en="700 instead of 1600. `=` swapped the bow's 900 for the hairpin's 700. You have to add them up!",
            ja="1600じゃなくて700。`=` で弓の900がヘアピンの700に入れ替わった。足さなきゃ！",
        ),
        ERR_COUNTS_INSTEAD_OF_SUM: line(
            pt_br="Deu 2: dois SR, certinho! Mas a pergunta é quanto eles valem, não quantos são.",
            en="You got 2: two SR, spot on! But the question is what they're worth, not how many.",
            ja="2になった、SRは2個で正解！でも聞いてるのは個数じゃなくて価値だよ。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="1600 de ouro em material de evento! Mesmo laço, pergunta nova, e você nem precisou de cola!",
            en="1,600 gold in event material! Same loop, new question, and you didn't even need the cheat sheet!",
            ja="イベント素材で1600ゴールド！同じループで新しい質問、しかもカンペなし！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="1600! Com cola, mas fechou. Na próxima eu aposto que sai de cabeça.",
            en="1,600! With the cheat sheet, but it closed. Next time I bet you'll do it from memory.",
            ja="1600！カンペ付きだけど完成。次はきっと自力でできるよ。",
        ),
    },
)
