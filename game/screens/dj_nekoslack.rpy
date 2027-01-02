## NekoSlack: a janela do chat fica à direita, e a cena continua embaixo e à esquerda dela.
## Uso no capítulo:
##     $ dj_open_chat("general")          # ou o id de uma pessoa, para mensagem direta
##     chat_bento "Mensagem."             # aparece no chat e espera o clique
##     menu:                              # com o chat aberto, as opções viram respostas ali dentro
##         "Texto que ele manda":
##             ...
##         "Virar o celular." (is_action=True):   # o que ele faz, em vez de escrever
##             ...
##     $ dj_close_chat()
## Spec: openspec/changes/add-nekoslack/proposal.md

init -1 python:
    from engines.story.chat import MEMBER_PLAYER, ChatMember, chat_rows, with_message

    DJ_CHAT_REPLY_SCREEN = "dj_chat_reply"

    def dj_open_chat(channel_id):
        """Abre a janela com a conversa vazia."""
        global dj_chat_channel, dj_chat_messages
        dj_chat_channel = channel_id
        dj_chat_messages = []
        renpy.show_screen("dj_chat")

    def dj_close_chat():
        global dj_chat_channel, dj_chat_messages
        ## Primeiro esconde: ao sair, a tela pode se redesenhar e ainda precisa saber qual é o canal.
        renpy.hide_screen("dj_chat")
        dj_chat_channel = ""
        dj_chat_messages = []

    def dj_post_message(member_id, text):
        global dj_chat_messages
        dj_chat_messages = with_message(dj_chat_messages, member_id, renpy.substitute(text))

    def dj_post_reply(caption, choice):
        """Publica no chat a resposta escolhida, menos quando a opção é uma ação dele."""
        if dj_chat_channel and not choice.kwargs.get("is_action"):
            dj_post_message(MEMBER_PLAYER, caption)

    def dj_chat_title():
        """Nome do canal; se não for canal, é mensagem direta com essa pessoa."""
        if dj_chat_channel in DJ_CHAT_CHANNELS:
            return __(DJ_CHAT_CHANNELS[dj_chat_channel])
        mentor_name = __(DJ_CHAT_MEMBERS[dj_chat_channel].name)
        return __("DM com [mentor_name]").replace("[mentor_name]", mentor_name)

    class DJChatCharacter(object):
        """Quem fala pelo chat. É um Character comum por dentro: voz, Histórico, avanço rápido e tradução funcionam."""

        def __init__(self, member):
            self.member_id = member.member_id
            self.character = Character(member.name, color=member.color, screen="dj_chat_line", what_slow_cps=0)

        def __call__(self, what, **kwargs):
            dj_play_sfx(DJ_SFX_CHAT)
            dj_post_message(self.member_id, what)
            self.character(what, **kwargs)

        def predict(self, what):
            return self.character.predict(what)

define DJ_CHAT_CHANNELS = {
    "general": _("#geral"),
    "data_alerts": _("#dados-alertas"),
    "random_memes": _("#random-memes"),
    "maintenance": _("#manutencao"),
}

define DJ_CHAT_MEMBERS = {
    member.member_id: member
    for member in (
        ChatMember("bento", _("Bento"), DJ_PASS, "images/avatars/avatar_bento.png"),
        ChatMember("lia", _("Lia"), DJ_GOLD, "images/avatars/avatar_lia.png"),
        ChatMember("yara", _("Yara"), DJ_PINK, "images/avatars/avatar_yara.png"),
        ChatMember("dora", _("Dora"), DJ_IDE_KEYWORD, "images/avatars/avatar_dora.png"),
        ChatMember("iris", _("Íris"), DJ_IDE_NUMBER, "images/avatars/avatar_iris.png"),
        ChatMember("zeca", "ZecaPudim", DJ_LIGHT_TEXT, "images/avatars/avatar_zeca.png"),
        ChatMember("gamer", _("Jogador"), DJ_SOFT_ON_DARK),
        ChatMember("alert_bot", _("Alerta"), DJ_FAIL),
        ChatMember("building", _("Prédio"), DJ_SOFT_ON_DARK),
        ChatMember("maintenance_team", _("Manutenção"), DJ_SOFT_ON_DARK),
        ChatMember("ticket_bot", _("Chamado"), DJ_FAIL),
    )
}

define chat_bento = DJChatCharacter(DJ_CHAT_MEMBERS["bento"])
define chat_lia = DJChatCharacter(DJ_CHAT_MEMBERS["lia"])
define chat_yara = DJChatCharacter(DJ_CHAT_MEMBERS["yara"])
define chat_dora = DJChatCharacter(DJ_CHAT_MEMBERS["dora"])
define chat_iris = DJChatCharacter(DJ_CHAT_MEMBERS["iris"])
define chat_zeca = DJChatCharacter(DJ_CHAT_MEMBERS["zeca"])
define chat_gamer = DJChatCharacter(DJ_CHAT_MEMBERS["gamer"])
define chat_alert = DJChatCharacter(DJ_CHAT_MEMBERS["alert_bot"])
define chat_building = DJChatCharacter(DJ_CHAT_MEMBERS["building"])
define chat_maintenance = DJChatCharacter(DJ_CHAT_MEMBERS["maintenance_team"])
define chat_ticket = DJChatCharacter(DJ_CHAT_MEMBERS["ticket_bot"])

## Acima dos personagens e abaixo do HUD (50) e do menu rápido (100).
define DJ_ZORDER_CHAT = 40
define DJ_CHAT_POS = (980, 80)
define DJ_CHAT_SIZE = (900, 700)
define DJ_CHAT_QUICK_MENU_POS = (120, 992)
define DJ_CHAT_QUICK_MENU_SIZE = (1680, 70)
define DJ_CHAT_HEADER_HEIGHT = 58
define DJ_CHAT_PADDING = 24
define DJ_CHAT_REPLIES_HEIGHT = 260
define DJ_CHAT_AVATAR_SIZE = 52
define DJ_CHAT_TEXT_WIDTH = 770
## Maior que qualquer conversa: o Ren'Py para no fim do conteúdo.
define DJ_CHAT_BOTTOM = 100000

screen dj_chat():
    zorder DJ_ZORDER_CHAT

    $ replies_height = DJ_CHAT_REPLIES_HEIGHT if renpy.get_screen(DJ_CHAT_REPLY_SCREEN) else DJ_CHAT_PADDING

    frame:
        pos DJ_CHAT_POS
        xysize DJ_CHAT_SIZE
        background dj_bordered_box(DJ_DARK_BG, DJ_CYAN, border=2)
        padding (2, 2)

        vbox:
            frame:
                xfill True
                ysize DJ_CHAT_HEADER_HEIGHT
                background Solid(DJ_INK)
                padding (DJ_CHAT_PADDING, 0)
                hbox:
                    spacing 12
                    yalign 0.5
                    text _("NekoSlack") font gui.name_text_font size 22 color DJ_CYAN
                    text "•" size 22 color DJ_MUTED_ON_DARK
                    text dj_chat_title() font gui.name_text_font size 22 color DJ_SOFT_ON_DARK substitute False

            ## A mensagem mais nova fica sempre à vista; as antigas saem por cima e continuam no Histórico.
            ## Uma janela nova a cada mensagem ou troca de altura: na mesma, o Ren'Py repõe a rolagem antiga por cima.
            for view_key index view_key in [(len(dj_chat_messages), replies_height)]:
                viewport:
                    ysize DJ_CHAT_SIZE[1] - DJ_CHAT_HEADER_HEIGHT - replies_height
                    yadjustment ui.adjustment(value=DJ_CHAT_BOTTOM)

                    vbox:
                        xfill True
                        spacing 10
                        null height 8
                        for row in chat_rows(dj_chat_messages):
                            use dj_chat_message(row)
                        null height 12
