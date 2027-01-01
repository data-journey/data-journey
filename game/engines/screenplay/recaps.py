"""As 2 linhas do resumo de cada episódio, na voz do protagonista. Nunca contam o que acontece dentro dele.

EN e JA são provisórios até o script freeze.
"""

from engines.screenplay.episodes import EPISODE_CH00
from engines.screenplay.lines import line
from engines.story.recap import Recap

RECAPS = {
    EPISODE_CH00: Recap(
        happened=line(
            pt_br="Vim ao Open House da PixelNeko e comprei uma discussão com um gráfico.",
            en="I came to the PixelNeko Open House and picked a fight with a chart.",
            ja="PixelNekoのオープンハウスに来て、グラフとケンカを始めた。",
        ),
        wants=line(
            pt_br="Passar nos testes da Yara.",
            en="Pass Yara's tests.",
            ja="ヤラのテストに合格したい。",
        ),
    ),
    "ch01_ep1": Recap(
        happened=line(
            pt_br="Passei nos três desafios do Open House e saí de lá com um crachá.",
            en="I passed the three Open House challenges and left with a badge.",
            ja="オープンハウスの3つのチャレンジに合格して、社員証をもらった。",
        ),
        wants=line(
            pt_br="Parecer que pertenço ao prédio quando a Yara chegar.",
            en="Look like I belong here when Yara arrives.",
            ja="ヤラが来たとき、ここの人間らしく見られたい。",
        ),
    ),
    "ch01_ep2": Recap(
        happened=line(
            pt_br="Escrevi meu primeiro programa em Python: a mensagem que recebe os jogadores novos.",
            en="I wrote my first Python program: the message that greets new players.",
            ja="初めてのPythonプログラムを書いた。新しいプレイヤーを迎えるメッセージだ。",
        ),
        wants=line(
            pt_br="Consertar os nomes tortos da mensagem antes que a Yara veja.",
            en="Fix the crooked names in the message before Yara sees them.",
            ja="メッセージの崩れた名前を、ヤラに見られる前に直したい。",
        ),
    ),
    "ch01_ep3": Recap(
        happened=line(
            pt_br="Consertei os nomes tortos e aprendi a ler um erro pela última linha.",
            en="I fixed the crooked names and learned to read an error from its last line.",
            ja="崩れた名前を直し、エラーは最後の行から読むと覚えた。",
        ),
        wants=line(
            pt_br="Ler um número na reunião sem gaguejar.",
            en="Read one number in the meeting without stuttering.",
            ja="会議で数字を1つ、つっかえずに読みたい。",
        ),
    ),
    "ch01_ep4": Recap(
        happened=line(
            pt_br="Meu número da reunião estava errado: o programa juntou textos em vez de somar.",
            en="My meeting number was wrong: the program joined text instead of adding.",
            ja="会議の数字は間違いだった。足し算ではなく、文字をつなげていた。",
        ),
        wants=line(
            pt_br="Responder ao Bento: quantas pessoas jogam o nosso jogo?",
            en="Answer Bento: how many people play our game?",
            ja="ベントの質問に答えたい。うちのゲームを遊んでいるのは何人？",
        ),
    ),
    "ch01_ep5": Recap(
        happened=line(
            pt_br="Escrevi a regra de quem está jogando: entrou há pouco tempo e jogou pelo menos uma partida.",
            en="I wrote the rule for who is playing: logged in recently and played at least one match.",
            ja="遊んでいる人のルールを書いた。最近ログインして、1回以上プレイした人だ。",
        ),
        wants=line(
            pt_br="Entregar o mural do Top 3 até as 14h12.",
            en="Deliver the Top 3 wall by 2:12 p.m.",
            ja="14時12分までにトップ3の掲示を仕上げたい。",
        ),
    ),
    "ch01_ep6": Recap(
        happened=line(
            pt_br="O Top 3 foi para o telão, com o Zeca, da minha guilda, em terceiro lugar.",
            en="The Top 3 went up on the big screen, with Zeca from my guild in third place.",
            ja="トップ3が大画面に出た。3位は、同じギルドのゼカだった。",
        ),
        wants=line(
            pt_br="Ver a minha regra bater com o número do telão.",
            en="See my rule match the number on the big screen.",
            ja="自分のルールの結果が、大画面の数字と合うところを見たい。",
        ),
    ),
    "ch01_ep7": Recap(
        happened=line(
            pt_br="No servidor 7, o telão diz 1.200 jogadores, e a minha conta diz 968.",
            en="On server 7, the big screen says 1,200 players, and my count says 968.",
            ja="サーバー7は、大画面では1,200人。自分の計算では968人。",
        ),
        wants=line(
            pt_br="Achar o engano nas 232 fichas que sobraram.",
            en="Find the mistake in the 232 leftover records.",
            ja="残った232枚のカードから、間違いを見つけたい。",
        ),
    ),
    "ch01_ep8": Recap(
        happened=line(
            pt_br="Nas fichas que sobraram, achei contas quase iguais, no nível 1 e sem nenhuma partida.",
            en="In the leftover records, I found near-identical accounts, level 1, with zero matches.",
            ja="残ったカードに、そっくりなアカウントがあった。レベル1で、プレイは0回。",
        ),
        wants=line(
            pt_br="Fazer a mesma conta nos nove servidores antes do jantar.",
            en="Run the same count on all nine servers before dinner.",
            ja="夕食までに、9つのサーバー全部で同じ計算をしたい。",
        ),
    ),
    "ch01_ep9": Recap(
        happened=line(
            pt_br="Escrevi uma função que faz a conta em cada servidor e mandei para a Yara.",
            en="I wrote a function that runs the count on each server and sent it to Yara.",
            ja="サーバーごとに計算する関数を書いて、ヤラに送った。",
        ),
        wants=line(
            pt_br="Conseguir o contrato.",
            en="Get the contract.",
            ja="契約を勝ち取りたい。",
        ),
    ),
    "ch02_ep1": Recap(
        happened=line(
            pt_br="Contei 40 mil jogadores de verdade, e não os 50 mil da festa. Mesmo assim, ganhei o contrato.",
            en="I counted 40 thousand real players, not the 50 thousand of the party. I got the contract anyway.",
            ja="本当に遊んだのは4万人。お祝いの5万人ではなかった。それでも、契約をもらえた。",
        ),
        wants=line(
            pt_br="Mostrar que o contrato não foi sorte.",
            en="Show that the contract wasn't luck.",
            ja="契約がまぐれではなかったと見せたい。",
        ),
    ),
    "ch02_ep2": Recap(
        happened=line(
            pt_br="A minha função caiu na frente de todo mundo. Agora ela pula a ficha ruim e conta quantas pulou.",
            en="My function crashed in front of everyone. Now it skips the bad card and counts how many it skipped.",
            ja="みんなの前で、自分の関数が止まった。今は、だめなカードをとばして、その数を数える。",
        ),
        wants=line(
            pt_br="Entregar o ranking do evento até 16h47, sem ele cair.",
            en="Deliver the event ranking by 4:47 pm without it crashing.",
            ja="イベントのランキングを、16時47分までに止まらない形で届けたい。",
        ),
    ),
    "ch02_ep3": Recap(
        happened=line(
            pt_br=("O ranking saiu, com a regra antes dos nomes. O Zeca ficou em quarto. A Dora quer bandeirinhas."),
            en="The ranking is out, rule first, names later. Zeca came fourth. Dora wants little flags.",
            ja="名前を見る前にルールを書いて、ランキングが完成。ゼカは4位。ドラは国旗をつけたいと言う。",
        ),
        wants=line(
            pt_br="Pedir à Íris, do banco de dados, o país de cada jogador do ranking.",
            en="Ask Íris, who runs the database, for the country of each player in the ranking.",
            ja="データベース担当のイリスに、ランキングの人たちの国を教えてもらいたい。",
        ),
    ),
    "ch02_ep4": Recap(
        happened=line(
            pt_br="A Íris mandou os países em nove segundos, e um aviso: um deles vai precisar de mais espaço.",
            en="Íris sent the countries in nine seconds, with a warning: one of them will need more room.",
            ja="イリスは9秒で国のデータをくれた。「一つの国は、広い場所が必要」という忠告つきで。",
        ),
        wants=line(
            pt_br="Contar os jogadores de cada país e pôr as bandeiras no ranking da Dora.",
            en="Count the players of each country and put the flags on Dora's ranking.",
            ja="国ごとの人数を数えて、ドラのランキングに国旗をつけたい。",
        ),
    ),
    "ch02_ep5": Recap(
        happened=line(
            pt_br="4.100 contas dizem morar numa ilha pequena. Nenhuma jogou. O chat enche às 3 da manhã, calado.",
            en="4,100 accounts claim a tiny island. None of them played. The chat fills up at 3 a.m., silent.",
            ja="小さな島に4,100人分のアカウント。だれも遊んでいない。午前3時、チャットは満員で無言。",
        ),
        wants=line(
            pt_br="Provar que na ilha já é fim de tarde, e que por isso tanta gente entra às três da manhã.",
            en="Prove it's late afternoon on the island, and that's why so many people log in at 3 a.m.",
            ja="島ではもう夕方。だから午前3時に人が集まるのだと、証明したい。",
        ),
    ),
    "ch02_ep6": Recap(
        happened=line(
            pt_br="A teoria da ilha morreu: onze países criaram contas na mesma hora, às 3 da nossa madrugada.",
            en="The island theory died: eleven countries made accounts in the same hour, at our 3 a.m.",
            ja="島の説は消えた。11か国のアカウントが、こちらの午前3時台に作られていた。",
        ),
        wants=line(
            pt_br="Saber se alguém voltou no dia seguinte. A Íris diz um número; o servidor, outro. Qual errou?",
            en="Find out if anyone came back the next day. Íris says one number, the server another. Who's wrong?",
            ja="次の日も来た人はいるのか。イリスとサーバーの数字が違う。間違いはどっち？",
        ),
    ),
    "ch02_ep7": Recap(
        happened=line(
            pt_br="Quem chegou e quem ficou são dois números. Um script antigo somou os dois e chamou de relatório.",
            en="Who arrived and who stayed are two numbers. An old script added them up and called it a report.",
            ja="来た人と、残った人は、別の数。古いスクリプトが足して、レポートにしていた。",
        ),
        wants=line(
            pt_br="Abrir o script que ninguém abre. A Lia sabe de quem ele é. Ela quer que falte luz.",
            en="Open the script nobody opens. Lia knows whose it is. She's hoping for a blackout.",
            ja="だれも開かないスクリプトを開きたい。だれのものか、リアは知っている。停電を祈っている。",
        ),
    ),
    "ch02_ep8": Recap(
        happened=line(
            pt_br="O script era da Lia. Ela prometeu outro para amanhã às nove, e ele disse: a gente.",
            en="The script was Lia's. She promised a new one by nine tomorrow, and he said: we will.",
            ja="スクリプトはリアのものだった。「明日の9時」と約束したリアに、彼は「2人で」と言った。",
        ),
        wants=line(
            pt_br="Terminar antes das nove da manhã. E descobrir quem chamou o elevador às onze da noite.",
            en="Finish before nine in the morning. And find out who called the elevator at eleven at night.",
            ja="朝9時までに終わらせたい。あと、夜11時にエレベーターを呼んだのがだれか、知りたい。",
        ),
    ),
    "ch02_ep9": Recap(
        happened=line(
            pt_br="O script novo roda. Mas o total passa do número da Íris em 340 contas, e a Lia acha que errou.",
            en="The new script runs. But its total beats Íris's number by 340, and Lia thinks it's her mistake.",
            ja="新しいスクリプトは動いた。でも、イリスの数より340多い。リアは自分のミスだと思っている。",
        ),
        wants=line(
            pt_br="Um relatório que não minta. O Bento já anunciou, e a Dora quer um uau às 17h31.",
            en="A report that doesn't lie. Bento already announced it, and Dora wants a wow at 5:31 p.m.",
            ja="うそをつかないレポート。ベントはもう発表した。ドーラは17時31分に「わあ」がほしい。",
        ),
    ),
}
