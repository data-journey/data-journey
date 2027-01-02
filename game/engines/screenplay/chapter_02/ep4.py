"""Roteiro do episódio 2.4: as falas dos 2 desafios, na ordem em que aparecem na tela."""

from engines.challenges.count_countries.rules import (
    ERR_ALWAYS_ONE,
    ERR_ALWAYS_ZERO,
    ERR_BLANK,
    ERR_NOT_A_NUMBER,
    ERR_ONE_TOO_MANY,
    ERR_OTHER_COUNTS,
    LINE_ADD,
    LINE_OPEN,
)
from engines.challenges.count_countries.rules import ERR_PYTHON as ERR_COUNT_PYTHON
from engines.challenges.match_ids.rules import (
    ERR_BACKWARDS,
    ERR_EVERYONE,
    ERR_NO_QUESTION,
    ERR_NOBODY,
    ERR_OTHER_PLAYERS,
    LINE_MATCH,
)
from engines.challenges.match_ids.rules import ERR_PYTHON as ERR_MATCH_PYTHON
from engines.core.mentors import FEEDBACK_PASS_B, FEEDBACK_PASS_HIGH, MENTOR_LIA, MENTOR_YARA
from engines.data.glossary_model import NOTE_COUNT_GROUP, NOTE_MATCH_BY_ID
from engines.screenplay.lines import ChallengeLines, briefing, line, say, step, walkthrough

# Desafio 2.4 A -------------------------------------------------------------------------
COUNT_COUNTRIES = ChallengeLines(
    title=line(pt_br="Um montinho por país", en="One Pile per Country", ja="国ごとに、ひと山"),
    prompt=line(
        pt_br=(
            "A Dora quer saber quantos jogadores há por bandeira. Do jeito que está, todo país termina com 1.\n"
            "Linha 5: país novo começa com o montinho vazio. Linha 6: some 1 ao que o montinho já tem.\n"
            "Clique em TESTAR: cada país sai com o total dele."
        ),
        en=(
            "Dora wants to know how many players there are per flag. Right now, every country ends with 1.\n"
            "Line 5: a new country starts with an empty pile. Line 6: add 1 to what the pile already has.\n"
            "Click TEST: each country comes out with its own total."
        ),
        ja=(
            "ドラが知りたいのは、国旗ごとの人数。今は、どの国も1で終わってしまう。\n"
            "5行目：新しい国は、からっぽの山から始める。6行目：今ある数に1を足す。\n"
            "「テスト」をクリック。国ごとの合計が出ればいい。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="Aqui cada grão é um jogador só! Caiu num país novo? Abre um montinho! Já tem? Mais um grão!",
            en="Here each bean is just one player! New country? Open a pile! Already has one? One more bean!",
            ja="ここでは豆1つが、プレイヤー1人だけ！新しい国なら山を作る！もう山がある？じゃあ、もう1つ！",
        ),
        concept=line(
            pt_br=(
                "O dicionário guarda um contador para cada nome: o nome é a chave, o total é o valor.\n"
                "`if nome not in totais` pergunta se o nome ainda não está lá. Se não está, ganha um contador. "
                "Depois, com ou sem contador novo, soma 1."
            ),
            en=(
                "The dictionary keeps one counter per name: the name is the key, the total is the value.\n"
                "`if name not in totals` asks whether the name isn't there yet. If it isn't, it gets a counter. "
                "Then, new counter or not, add 1."
            ),
            ja=(
                "辞書に、名前ごとのカウンターを入れる。名前がキーで、合計が値。\n"
                "`if name not in totals` は「まだ無い？」という質問。無ければカウンターを作る。"
                "そのあと、新しくても古くても1を足す。"
            ),
        ),
        example=(
            'snacks = ["pie", "tea", "pie"]\ntotals = {}\nfor snack in snacks:\n'
            "    if snack not in totals:\n        totals[snack] = 0\n"
            "    totals[snack] = totals[snack] + 1\nprint(totals)\n# {'pie': 2, 'tea': 1}"
        ),
        controls=line(
            pt_br="Digitar: escreva as linhas 5 e 6 · Montar com blocos · TESTAR confere 3 listas · Dica.",
            en="Type: write lines 5 and 6 · Build with blocks · TEST checks 3 lists · Hint.",
            ja="入力する：5行目と6行目を書く ・ ブロックで組む ・ 「テスト」で3つのリストを確認 ・ ヒント。",
        ),
        note_id=NOTE_COUNT_GROUP,
    ),
    pretest=say(
        MENTOR_LIA,
        pt_br="Roda! Conta quantas vezes tem Brazil na linha 1 e olha quanto deu!",
        en="Run it! Count how many times Brazil is on line 1 and see what came out!",
        ja="実行して！1行目に Brazil が何回あるか数えて、結果と比べて！",
    ),
    hints={
        1: say(
            MENTOR_YARA,
            pt_br="São duas perguntas. Quanto tem um montinho que acabou de abrir? E depois de mais um grão?",
            en="Two questions. How much is in a pile that was just opened? And after one more bean?",
            ja="質問は2つ。作ったばかりの山には、いくつある？もう1粒入れたら、いくつになる？",
        ),
        2: say(
            MENTOR_LIA,
            pt_br="Montinho novo é vazio, e vazio é zero! O grão entra na linha 6, e ela olha quanto já tinha!",
            en="A new pile is empty, and empty is zero! The bean goes in on line 6, which looks at what was there!",
            ja="新しい山はからっぽ、つまりゼロ！豆を入れるのは6行目。今ある数を見てから足す！",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=(
                "Cola com buraco!\n`counts[country] = ___`\n`counts[country] = counts[country] + ___`\n"
                "Quantos grãos tem um montinho que acabou de nascer? E quantos chegam por vez?"
            ),
            en=(
                "Cheat sheet with gaps!\n`counts[country] = ___`\n`counts[country] = counts[country] + ___`\n"
                "How many beans in a pile that was just born? And how many arrive at a time?"
            ),
            ja=(
                "穴あきカンペ！\n`counts[country] = ___`\n`counts[country] = counts[country] + ___`\n"
                "生まれたばかりの山に、豆はいくつ？1回に来る豆は、いくつ？"
            ),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_OPEN,
            pt_br="A linha 4 só deixa passar país que ainda não tem montinho! Aqui a gente abre um pra ele!",
            en="Line 4 only lets in a country that has no pile yet! Here we open one for it!",
            ja="4行目を通るのは、まだ山がない国だけ！ここで、その国の山を作る！",
        ),
        step(
            LINE_OPEN,
            pt_br="Ninguém contou nada ainda, então ele abre vazio: `0`! O grão vem na linha de baixo!",
            en="Nothing was counted yet, so it opens empty: `0`! The bean comes on the next line!",
            ja="まだ何も数えてないから、からっぽの `0`！豆は次の行で入れる！",
        ),
        step(
            LINE_ADD,
            pt_br="Essa roda pra todo grão! Pega o que já tinha e põe mais um: `counts[country] + 1`!",
            en="This one runs for every bean! Take what was there and add one: `counts[country] + 1`!",
            ja="この行は、豆ごとに毎回動く！今ある数に1を足す：`counts[country] + 1`！",
        ),
    ),
    feedback={
        ERR_BLANK: line(
            pt_br="Tem linha vazia depois do `=`! A 5 diz quanto tem no começo, e a 6, quanto fica depois!",
            en="There's a line with nothing after the `=`! Line 5 is the start, and line 6 is what it becomes!",
            ja="`=` のあとが空っぽの行がある！5行目は最初の数、6行目は足したあとの数！",
        ),
        ERR_NOT_A_NUMBER: line(
            pt_br="Só dá pra somar 1 com número, e sem aspas! O montinho é `counts[country]`, não a mesa toda!",
            en="You can only add 1 to a number, without quotes! The pile is `counts[country]`, not the table!",
            ja="1を足せるのは数だけ！数に引用符はいらない！山1つは `counts[country]`。テーブル全部じゃないよ！",
        ),
        ERR_COUNT_PYTHON: line(
            pt_br="O Python parou! Confere os nomes, `counts` e `country`, e se os colchetes abrem e fecham!",
            en="Python stopped! Check the names, `counts` and `country`, and that the brackets open and close!",
            ja="Pythonが止まった！`counts` と `country` の名前、角かっこの開きと閉じを確認！",
        ),
        ERR_ALWAYS_ONE: line(
            pt_br="Todo mundo com 1! A linha 6 troca o montinho por um novo, em vez de somar ao que já tinha!",
            en="Everyone has 1! Line 6 swaps the pile for a new one instead of adding to what was there!",
            ja="みんな1のまま！6行目が、今ある数に足さずに、山を作り直してる！",
        ),
        ERR_ALWAYS_ZERO: line(
            pt_br="Tudo zero! O montinho abriu certinho, mas nenhum grão entrou! Falta o mais um na linha 6!",
            en="All zeros! The pile opened just fine, but no bean went in! Line 6 is missing the plus one!",
            ja="全部ゼロ！山はちゃんとできたけど、豆が入ってない！6行目に「足す1」が必要！",
        ),
        ERR_ONE_TOO_MANY: line(
            pt_br="Um grão a mais em cada país! O montinho já abriu com um, e a linha 6 pôs outro! Abre vazio!",
            en="One extra bean per country! The pile opened with one, and line 6 added another! Open it empty!",
            ja="どの国も1粒多い！最初から1つ入ってて、6行目でもう1つ！からっぽで始めて！",
        ),
        ERR_OTHER_COUNTS: line(
            pt_br="Esse total não bate com a lista! Começa vazio, e cada vez que o país aparece, só mais um!",
            en="That total doesn't match the list! Start empty, and add just one each time a country shows up!",
            ja="リストと合計が合わない！からっぽから始めて、国が出るたびに1つだけ足す！",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Cada país com o seu montinho! Nenhum grão no chão! Quer dizer, nenhum DESSES!",
            en="Each country with its own pile! Not one bean on the floor! Well, none of THESE!",
            ja="国ごとに、きれいな山！床に落ちた豆はゼロ！えっと、「この中では」ゼロ！",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Deu certo! Abre vazio, soma um! Agora é só repetir cinquenta mil vezes, e quem repete é ele!",
            en="It worked! Open empty, add one! Now just repeat it fifty thousand times, and Python does that!",
            ja="できた！からっぽで始めて、1を足す！あとは5万回くり返すだけ。やるのはPython！",
        ),
    },
)

# Desafio 2.4 B -------------------------------------------------------------------------
MATCH_IDS = ChallengeLines(
    title=line(pt_br="Quem está nos dois lados", en="Who Is on Both Sides", ja="両方にいる人"),
    prompt=line(
        pt_br=(
            "`country_ids` diz quem mora no país. `event_ids` diz quem jogou o evento.\n"
            "Linha 5: o `if` pergunta se o `player_id` está na lista. Hoje ele pergunta na lista errada.\n"
            "Clique em TESTAR: saem só os ids que aparecem nas duas listas."
        ),
        en=(
            "`country_ids` says who lives in the country. `event_ids` says who played the event.\n"
            "Line 5: the `if` asks whether `player_id` is in the list. Right now it asks the wrong list.\n"
            "Click TEST: only the ids that are in both lists come out."
        ),
        ja=(
            "`country_ids` はその国に住む人。`event_ids` はイベントで遊んだ人。\n"
            "5行目：`if` で、`player_id` がリストにいるかを聞く。今は、聞く相手が違う。\n"
            "「テスト」をクリック。両方のリストにいる `id` だけが出ればいい。"
        ),
    ),
    briefing=briefing(
        situation=line(
            pt_br="A lista do país diz onde moram. Não diz quem jogou. Pergunta pra outra lista.",
            en="The country list says where they live. It doesn't say who played. Ask the other list.",
            ja="国のリストは、住んでいる場所だけ。遊んだかは書いていない。もう一つのリストに聞いて。",
        ),
        concept=line(
            pt_br=(
                "`valor in lista` responde `True` se o valor está na lista, e `False` se não está.\n"
                "Cruzar é pegar cada id de um lado e perguntar ao outro. Quem não tem par também é resposta."
            ),
            en=(
                "`value in values` answers `True` if the value is in the list, and `False` if it isn't.\n"
                "Crossing means taking each id from one side and asking the other. Having no match is an answer too."
            ),
            ja=(
                "`value in values` は、リストにあれば `True`、なければ `False`。\n"
                "片方の `id` を1つずつ取って、もう片方に聞く。相手がいないことも、答えになる。"
            ),
        ),
        example=(
            'guests = ["Ana", "Leo"]\narrived = ["Leo", "Bia"]\nfor name in guests:\n'
            "    if name in arrived:\n        print(name)\n# Leo"
        ),
        controls=line(
            pt_br="Digitar: escreva a pergunta da linha 5 · Montar com blocos · TESTAR confere 3 países · Dica.",
            en="Type: write the question on line 5 · Build with blocks · TEST checks 3 countries · Hint.",
            ja="入力する：5行目の質問を書く ・ ブロックで組む ・ 「テスト」で3か国を確認 ・ ヒント。",
        ),
        note_id=NOTE_MATCH_BY_ID,
    ),
    pretest=say(
        MENTOR_YARA,
        pt_br="Roda. Ele vai dizer que todos jogaram. Desconfia.",
        en="Run it. It will say everyone played. Doubt it.",
        ja="実行して。全員が遊んだ、と出る。疑って。",
    ),
    hints={
        1: say(
            MENTOR_LIA,
            pt_br="Perguntar na lista do país se ele é do país é igual perguntar na padaria se tem pão!",
            en="Asking the country list if they're from the country is like asking a bakery if it has bread!",
            ja="国のリストに「この国の人？」って聞くのは、パン屋で「パンある？」って聞くのと同じ！",
        ),
        2: say(
            MENTOR_YARA,
            pt_br="A palavra é `in`. De um lado dela, um id. Do outro, a lista de quem jogou.",
            en="The word is `in`. On one side, one id. On the other, the list of who played.",
            ja="使う言葉は `in`。左に `id` を1つ。右に、遊んだ人のリスト。",
        ),
        3: say(
            MENTOR_LIA,
            pt_br=("Cola com buraco!\n`player_id in ___`\nFalta a lista de quem jogou! A do país você já tem na mão!"),
            en=(
                "Cheat sheet with gaps!\n`player_id in ___`\n"
                "The gap is the list of who played! The country one is already in your hand!"
            ),
            ja=("穴あきカンペ！\n`player_id in ___`\n穴に入るのは、遊んだ人のリスト！国のリストは、もう手の中！"),
        ),
    },
    walkthrough=walkthrough(
        step(
            LINE_MATCH,
            pt_br="O `for` já tira os ids da lista do país! Perguntar pra ela de novo dá sempre sim!",
            en="The `for` already takes the ids from the country list! Asking it again is always a yes!",
            ja="`for` は国のリストから `id` を取ってる！同じリストに聞いたら、答えはいつも「はい」！",
        ),
        step(
            LINE_MATCH,
            pt_br="Quem sabe quem jogou é a outra lista: `event_ids`! É pra ela que a gente pergunta!",
            en="The other list knows who played: `event_ids`! That's the one we ask!",
            ja="遊んだ人を知ってるのは、もう一つのリスト `event_ids`！聞くのはそっち！",
        ),
        step(
            LINE_MATCH,
            pt_br="Um id de cada vez, `in`, e a lista do evento: `player_id in event_ids`! Achou o par, entra!",
            en="One id at a time, `in`, and the event list: `player_id in event_ids`! Found its match, it's in!",
            ja="`id` を1つ、`in`、イベントのリスト：`player_id in event_ids`！相手がいたら合格！",
        ),
    ),
    feedback={
        ERR_NO_QUESTION: line(
            pt_br="O `if` ficou sem pergunta. Pergunte se o `player_id` está em `event_ids`.",
            en="The `if` has no question. Ask whether `player_id` is in `event_ids`.",
            ja="`if` に質問がない。`player_id` が `event_ids` にいるか、聞く。",
        ),
        ERR_MATCH_PYTHON: line(
            pt_br="O Python parou. Confira os nomes `player_id` e `event_ids`. No meio, só a palavra `in`.",
            en="Python stopped. Check the names `player_id` and `event_ids`. Between them, only the word `in`.",
            ja="Pythonが止まった。`player_id` と `event_ids` の名前を確認。間には `in` だけ。",
        ),
        ERR_EVERYONE: line(
            pt_br="Todos jogaram? O `P08` não está no evento. Essa pergunta diz sim pra qualquer um.",
            en="Everyone played? `P08` isn't in the event. That question says yes to anybody.",
            ja="全員？`P08` はイベントにいない。その質問は、だれにでも「はい」と答える。",
        ),
        ERR_NOBODY: line(
            pt_br="Ninguém entrou. O `P12` está nas duas listas. Procure um id na lista. Não compare com ela inteira.",
            en="Nobody got in. `P12` is in both lists. Look for one id in the list. Don't compare it with all of it.",
            ja="だれも入らない。`P12` は両方にいる。リスト全体と比べず、中に `id` があるかを聞く。",
        ),
        ERR_BACKWARDS: line(
            pt_br="Você separou quem não jogou. É útil, e é o contrário. Tire o `not`.",
            en="You picked who didn't play. Useful, and the opposite. Take the `not` out.",
            ja="遊んでいない人が出た。役には立つけれど、逆。`not` を外して。",
        ),
        ERR_OTHER_PLAYERS: line(
            pt_br="Não são os ids das duas listas. O `if` olha um `player_id` por vez, dentro de `event_ids`.",
            en="Those aren't the ids in both lists. The `if` looks at one `player_id` at a time, in `event_ids`.",
            ja="両方にいる `id` になっていない。`if` は `player_id` を1つずつ、`event_ids` の中で探す。",
        ),
        FEEDBACK_PASS_HIGH: line(
            pt_br="Dois do Brazil. Dois do Japan. E o último teste também está certo. Lê ele de novo.",
            en="Two from Brazil. Two from Japan. And the last test is right too. Read it again.",
            ja="Brazil は2人。Japan も2人。最後のテストも、正しい。もう一度、読んで。",
        ),
        FEEDBACK_PASS_B: line(
            pt_br="Cruzou. Zero também é resposta. Não conserta o que não está quebrado.",
            en="Crossed. Zero is an answer too. Don't fix what isn't broken.",
            ja="照合できた。ゼロも答え。壊れていないものは、直さないで。",
        ),
    },
)
