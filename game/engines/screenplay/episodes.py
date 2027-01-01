"""Os episódios do jogo: número, semana, dia e título. Títulos de openspec/specs/story-script/ch01.md e ch02.md.

EN e JA dos títulos são provisórios até o script freeze.
"""

from engines.screenplay.lines import line
from engines.story.episodes import Episode

EPISODE_CH00 = "ch00"

_WEEK_1_MONDAY = line(pt_br="Semana 1 • Segunda", en="Week 1 • Monday", ja="第1週 • 月曜日")
_WEEK_1_TUESDAY = line(pt_br="Semana 1 • Terça", en="Week 1 • Tuesday", ja="第1週 • 火曜日")
_WEEK_1_WEDNESDAY = line(pt_br="Semana 1 • Quarta", en="Week 1 • Wednesday", ja="第1週 • 水曜日")
_WEEK_1_THURSDAY = line(pt_br="Semana 1 • Quinta", en="Week 1 • Thursday", ja="第1週 • 木曜日")
_WEEK_1_FRIDAY = line(pt_br="Semana 1 • Sexta", en="Week 1 • Friday", ja="第1週 • 金曜日")
_WEEK_2_MONDAY = line(pt_br="Semana 2 • Segunda", en="Week 2 • Monday", ja="第2週 • 月曜日")
_WEEK_2_TUESDAY = line(pt_br="Semana 2 • Terça", en="Week 2 • Tuesday", ja="第2週 • 火曜日")
_WEEK_2_WEDNESDAY = line(pt_br="Semana 2 • Quarta", en="Week 2 • Wednesday", ja="第2週 • 水曜日")
_WEEK_2_THURSDAY = line(pt_br="Semana 2 • Quinta", en="Week 2 • Thursday", ja="第2週 • 木曜日")
_WEEK_2_FRIDAY = line(pt_br="Semana 2 • Sexta", en="Week 2 • Friday", ja="第2週 • 金曜日")

_EPISODES = (
    Episode(
        EPISODE_CH00,
        "",
        line(pt_br="Capítulo 0", en="Chapter 0", ja="第0章"),
    ),
    Episode(
        "ch01_ep1",
        "1.1",
        line(pt_br="Bom dia, VISITOR", en="Good Morning, VISITOR", ja="おはよう、VISITOR"),
        _WEEK_1_MONDAY,
    ),
    Episode(
        "ch01_ep2",
        "1.2",
        line(
            pt_br="Bem-vindo, espaço espaço LUNA",
            en="Welcome, Space Space LUNA",
            ja="ようこそ、スペース スペース LUNA",
        ),
        _WEEK_1_MONDAY,
    ),
    Episode(
        "ch01_ep3",
        "1.3",
        line(pt_br="Trinta mil e cinquenta aplausos", en="Thirty Thousand and Fifty Claps", ja="三万五十の拍手"),
        _WEEK_1_TUESDAY,
    ),
    Episode(
        "ch01_ep4",
        "1.4",
        line(pt_br="Sentimos sua falta", en="We Miss You", ja="会えなくて、さびしいです"),
        _WEEK_1_TUESDAY,
    ),
    Episode(
        "ch01_ep5",
        "1.5",
        line(pt_br="O terceiro lugar pega ônibus", en="Third Place Takes the Bus", ja="三位はバスで帰る"),
        _WEEK_1_WEDNESDAY,
    ),
    Episode(
        "ch01_ep6",
        "1.6",
        line(pt_br="Mil e duzentos, menos alguém", en="Twelve Hundred, Minus Someone", ja="千二百人、ひく誰か"),
        _WEEK_1_WEDNESDAY,
    ),
    Episode(
        "ch01_ep7",
        "1.7",
        line(pt_br="O vento mistura as pessoas", en="The Wind Mixes People Up", ja="風は人を混ぜる"),
        _WEEK_1_THURSDAY,
    ),
    Episode(
        "ch01_ep8",
        "1.8",
        line(
            pt_br="A primeira coisa com o nome dele",
            en="The First Thing with His Name on It",
            ja="初めて自分の名前がついたもの",
        ),
        _WEEK_1_THURSDAY,
    ),
    Episode(
        "ch01_ep9",
        "1.9",
        line(pt_br="Ninguém queria", en="Nobody Wanted It", ja="誰も望んでいなかった"),
        _WEEK_1_FRIDAY,
    ),
    Episode(
        "ch02_ep1",
        "2.1",
        line(pt_br="Terceira linha", en="Third Line", ja="3行目"),
        _WEEK_2_MONDAY,
    ),
    Episode(
        "ch02_ep2",
        "2.2",
        line(pt_br="O empate", en="The Tie", ja="同点"),
        _WEEK_2_MONDAY,
    ),
    Episode(
        "ch02_ep3",
        "2.3",
        line(pt_br="Primeiro. Segundo.", en="First. Second.", ja="第一に。第二に。"),
        _WEEK_2_TUESDAY,
    ),
    Episode(
        "ch02_ep4",
        "2.4",
        line(pt_br="Todo mundo mora na ilha", en="Everyone Lives on the Island", ja="みんな島に住んでいる"),
        _WEEK_2_TUESDAY,
    ),
    Episode(
        "ch02_ep5",
        "2.5",
        line(pt_br="Onze fusos", en="Eleven Time Zones", ja="11のタイムゾーン"),
        _WEEK_2_WEDNESDAY,
    ),
    Episode(
        "ch02_ep6",
        "2.6",
        line(pt_br="Recibo", en="Receipt", ja="受け取りのサイン"),
        _WEEK_2_WEDNESDAY,
    ),
    Episode(
        "ch02_ep7",
        "2.7",
        line(pt_br="# depois eu arrumo", en="# I'll fix it later", ja="# あとで直す"),
        _WEEK_2_THURSDAY,
    ),
    Episode(
        "ch02_ep8",
        "2.8",
        line(pt_br="Pizza quente", en="Hot Pizza", ja="あつあつのピザ"),
        _WEEK_2_THURSDAY,
    ),
    Episode(
        "ch02_ep9",
        "2.9",
        line(pt_br="Boa, Lia", en="Good One, Lia", ja="リア、よくやった"),
        _WEEK_2_FRIDAY,
    ),
)

EPISODES = {episode.episode_id: episode for episode in _EPISODES}
