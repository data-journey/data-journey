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
from engines.data.glossary import NOTE_ALGO_IF_ELSE, NOTE_LOOP_ACCUMULATOR
from engines.screenplay.chapter_00 import LOOP_SUM
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Extra — Faxina Pré-Evento (revisão de IF/ELIF/ELSE com regra nova). Mentora: Yara.
EVENT_FILTER = ChallengeLines(
    title=line(
        pt_br="Treino: Faxina Pré-Evento",
        en="Training: Pre-Event Cleanup",
        ja="トレーニング：イベント前の大掃除",
    ),
    prompt=line(
        pt_br=(
            "O evento vai usar SR como material, então o filtro de ontem ficou velho.\nResultado certo: SSR "
            "→ LOCK_SSR · SR → KEEP · R e C → SELL.\nEscolha a condição e a ação de cada regra (◀ ▶), ajuste "
            "a ordem (▲ ▼) e teste."
        ),
        en=(
            "The event will use SR as material, so yesterday's filter is out of date.\nRight result: SSR → "
            "LOCK_SSR · SR → KEEP · R and C → SELL.\nPick each rule's condition and action (◀ ▶), set their "
            "order (▲ ▼) and test."
        ),
        ja=(
            "イベントでSRを素材に使うから、昨日のフィルターはもう古い。\n正解：SSR → LOCK_SS"
            "R ・ SR → KEEP ・ R と C → SELL。\n各ルールの条件とアクションを選んで"
            "（◀ ▶）、順番を整えて（▲ ▼）、テストしよう。"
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
                "O mesmo IF / ELIF / ELSE do Filtro de Mochila: a primeira regra verdadeira decide e o ELSE fica "
                "no fim. O que muda é quem entra em cada regra."
            ),
            en=(
                "The same IF / ELIF / ELSE as the Backpack Filter: the first true rule decides and ELSE goes "
                "last. What changes is who falls into each rule."
            ),
            ja=(
                "バックパックフィルターと同じ IF / ELIF / ELSE。最初に当てはまったルールが決まり"
                "で、ELSE は一番下。変わるのは、どのルールに誰が入るか。"
            ),
        ),
        example="IF hp == 0     -> \"GAME_OVER\"\nELIF hp < 20   -> \"WARNING\"\nELSE           -> \"OK\"",
        controls=line(
            pt_br=(
                "◀ ▶ troca a condição ou a ação · ▲ ▼ move a regra · ▶ TESTAR REGRAS roda a mochila inteira · "
                "Dica, se travar."
            ),
            en=(
                "◀ ▶ changes the condition or the action · ▲ ▼ moves the rule · ▶ TEST RULES runs the whole "
                "backpack · Hint, if you get stuck."
            ),
            ja=(
                "◀ ▶ で条件やアクションを変更 ・ ▲ ▼ でルールを移動 ・ ▶ ルールをテスト でバッグ全"
                "体を実行 ・ 困ったらヒント。"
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
            pt_br='Regra 1 continua `IF rarity == "SSR"` → LOCK_SSR. A Regra 2 tem que pegar só o "SR".',
            en='Rule 1 is still `IF rarity == "SSR"` → LOCK_SSR. Rule 2 must catch only "SR".',
            ja='ルール1は `IF rarity == "SSR"` → LOCK_SSR のまま。ルール2は "SR" だけを拾うこと。',
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                'Cola! Regra 1: IF rarity == "SSR" → "LOCK_SSR" | Regra 2: ELIF rarity == "SR" → "KEEP" | Regra 3: '
                'ELSE → "SELL".'
            ),
            en=(
                'Cheat sheet! Rule 1: IF rarity == "SSR" → "LOCK_SSR" | Rule 2: ELIF rarity == "SR" → "KEEP" | Rule 3: '
                'ELSE → "SELL".'
            ),
            ja=(
                'カンペ！ルール1：IF rarity == "SSR" → "LOCK_SSR" | ルール2：ELIF rarity == "SR" → "KEEP" | ルール3：'
                'ELSE → "SELL"'
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            pt_br="antes de mexer, relê o pedido novo: só o SR fica. O R agora vai pra venda.",
            en="before touching anything, reread the new request: only SR stays. R is now for sale.",
            ja="まず新しい依頼を読み直して。残すのはSRだけ。Rも売る側になったよ。",
        ),
        step(
            pt_br='o SSR continua intocável: `IF rarity == "SSR"` → LOCK_SSR, no topo.',
            en='the SSR is still untouchable: `IF rarity == "SSR"` → LOCK_SSR, at the top.',
            ja='SSRは今も守る：一番上に `IF rarity == "SSR"` → LOCK_SSR。',
        ),
        step(
            pt_br='a regra velha `in ("R", "SR")` guarda o R. Troca por `rarity == "SR"` → KEEP.',
            en='the old rule `in ("R", "SR")` keeps the R. Swap it for `rarity == "SR"` → KEEP.',
            ja='古い `in ("R", "SR")` だとRも残る。`rarity == "SR"` → KEEP に変えて。',
        ),
        step(
            pt_br="R e C sobraram juntos: o `ELSE` → SELL pega os dois. Testa!",
            en="R and C are what's left: `ELSE` → SELL catches both. Test it!",
            ja="残りはRとC。`ELSE` → SELL で両方拾える。テストして！",
        ),
    ),
    feedback={
        ERR_WRONG_ACTION: line(
            pt_br="O Silver Knight Shield ficou na mochila. Era a regra de ontem: hoje o R vai pra venda.",
            en="The Silver Knight Shield stayed in the backpack. That was yesterday's rule: today R is for sale.",
            ja="シルバーナイトシールドが残ってる。それは昨日のルール。今日はRも売るのよ。",
        ),
        ERR_UNMATCHED_ITEM: line(
            pt_br="Tem item que não bateu em regra nenhuma. Fecha com um `ELSE` no fundo pra ninguém sobrar.",
            en="Some item matched no rule at all. Close with an `ELSE` at the bottom so nothing is left over.",
            ja="どのルールにも合わないアイテムがあるわ。一番下を `ELSE` で締めて、取りこぼしをなくして。",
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
            "`sr_stock_value(items)` devolve 1600 (900 + 700).\nA função reaproveita o laço do desafio 2, "
            "com vícios novos: troque os ajustes (◀ ▶) e teste."
        ),
        en=(
            "The event needs to know what the backpack's SR material stock is worth.\nRight result: "
            "`sr_stock_value(items)` returns 1600 (900 + 700).\nThe function reuses the loop from challenge "
            "2, with new bad habits: change the settings (◀ ▶) and test."
        ),
        ja=(
            "イベント用に、バッグのSR素材の在庫がいくらになるか知りたい。\n正解：`sr_stock_va"
            "lue(items)` が 1600（900 + 700）を返す。\nチャレンジ2のループの使い"
            "回しで、新しいクセ付き。設定（◀ ▶）を直してテストしよう。"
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
                "The same `for` loop with a total as challenge 2: the total starts before, grows inside and "
                "comes out after. Only the `if` question changes: who counts now?"
            ),
            ja=(
                "チャレンジ2と同じ、total を使う `for` ループ。前で始めて、中で増やして、後で返す。"
                "変わるのは `if` の問いだけ。今回は誰を合計に入れる？"
            ),
        ),
        example="total = 0\nfor coin in [3, 4]:\n    total += coin\n# total: 0 → 3 → 7\nreturn total",
        controls=line(
            pt_br=(
                "◀ ▶ troca a opção de cada ajuste (S1–S4) · ▶ TESTAR LAÇO mostra o total item por item · Dica, "
                "se travar."
            ),
            en=(
                "◀ ▶ changes each setting (S1–S4) · ▶ TEST LOOP shows the total item by item · Hint, if you get "
                "stuck."
            ),
            ja=(
                "◀ ▶ で各設定（S1〜S4）を変更 ・ ▶ ループをテスト で total をアイテムごとに表"
                "示 ・ 困ったらヒント。"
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
            pt_br="a pergunta é sobre a mochila inteira, então o `return` só vem DEPOIS do laço.",
            en="the question is about the whole backpack, so `return` only comes AFTER the loop.",
            ja="聞かれてるのはバッグ全体。だから `return` はループのあと。",
        ),
        step(
            SLOT_CONDITION,
            pt_br='que item entra na conta? Só o material do evento: `item["rarity"] == "SR"`.',
            en='which item counts? Only the event material: `item["rarity"] == "SR"`.',
            ja='どのアイテムを数える？イベント素材だけ：`item["rarity"] == "SR"`',
        ),
        step(
            SLOT_OPERATION,
            pt_br='cada SR soma o próprio ouro: `total += item["sell_gold"]`. São dois SR!',
            en='each SR adds its own gold: `total += item["sell_gold"]`. There are two SR!',
            ja='SRごとに金貨を足す：`total += item["sell_gold"]`。SRは2つあるよ！',
        ),
        step(
            SLOT_TOTAL_INIT,
            pt_br="e o `total = 0` fica antes do `for`, pra soma não zerar a cada volta. Testa!",
            en="and `total = 0` stays before the `for`, so the sum doesn't reset each lap. Test it!",
            ja="`total = 0` は `for` の前。毎回リセットしないようにね。テストして！",
        ),
    ),
    feedback={
        ERR_INVALID_DRAFT: LOOP_SUM.feedback[ERR_INVALID_DRAFT],
        ERR_RETURN_INSIDE_LOOP: line(
            pt_br="Deu 10 e acabou. O `return` dentro do `for` entrega no primeiro item. A mochila tem seis.",
            en="It returned 10 and quit. `return` inside the `for` hands back after the first item. There are six.",
            ja="10を返して終わり。`for` の中の `return` は1個目で返すのよ。バッグには6個あるわ。",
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
            pt_br="Deu 700, só o último SR! O `total = 0` dentro do `for` apaga o Moonlight Bow na volta seguinte.",
            en="It's 700, only the last SR! `total = 0` inside the `for` wipes the Moonlight Bow on the next lap.",
            ja="700、最後のSRだけ！`for` の中の `total = 0` が次の周でムーンライトボウを消してる。",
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
