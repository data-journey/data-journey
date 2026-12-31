## Uma mensagem do NekoSlack: ícone, nome (só na primeira seguida) e texto.
## Spec: openspec/changes/add-nekoslack/proposal.md

screen dj_chat_message(row):
    $ member_name = player_name if row.is_mine else __(DJ_CHAT_MEMBERS[row.member_id].name)
    $ member_color = DJ_CYAN if row.is_mine else DJ_CHAT_MEMBERS[row.member_id].color
    $ avatar = "" if row.is_mine else DJ_CHAT_MEMBERS[row.member_id].avatar

    hbox:
        xoffset DJ_CHAT_PADDING
        spacing 16

        if not row.is_first:
            null width DJ_CHAT_AVATAR_SIZE
        elif avatar and renpy.loadable(avatar):
            add avatar xysize (DJ_CHAT_AVATAR_SIZE, DJ_CHAT_AVATAR_SIZE)
        else:
            frame:
                xysize (DJ_CHAT_AVATAR_SIZE, DJ_CHAT_AVATAR_SIZE)
                background dj_bordered_box(DJ_DARK_ELEVATED, member_color, border=2)
                padding (0, 0)
                text member_name[:1].upper() font gui.name_text_font size 24 color member_color align (0.5, 0.5) substitute False

        vbox:
            spacing 2
            if row.is_first:
                text member_name font gui.name_text_font size 21 color member_color substitute False
            text row.text size 25 color DJ_LIGHT_TEXT xmaximum DJ_CHAT_TEXT_WIDTH prefer_emoji True substitute False
