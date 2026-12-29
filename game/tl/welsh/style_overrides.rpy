# Welsh Font Overrides, Startup Language Prompt & Settings Toggle (Cymraeg / English)

translate welsh style sayori_text:
    font "tl/welsh/fonts/s1_welsh.ttf"

translate welsh style natsuki_text:
    font "tl/welsh/fonts/n1_welsh.ttf"

translate welsh style yuri_text:
    font "tl/welsh/fonts/y1_welsh.ttf"

translate welsh style monika_text:
    font "tl/welsh/fonts/m1_welsh.ttf"

default welsh_prompt_shown = False

# 1. Initial Startup Language Prompt
screen welsh_language_prompt():
    modal True
    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:
        vbox:
            xalign .5
            yalign .5
            spacing 30

            label _("Hoffech chi chwarae yn y Gymraeg?\nWould you like to play in Welsh?"):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 100

                textbutton _("Ie / Yes"):
                    action [
                        SetVariable("welsh_prompt_shown", True),
                        Hide("welsh_language_prompt"),
                        Language("welsh"),
                        Show("welsh_language_notice")
                    ]

                textbutton _("Na / No"):
                    action [
                        SetVariable("welsh_prompt_shown", True),
                        Hide("welsh_language_prompt"),
                        Language(None),
                        Show("welsh_language_notice")
                    ]

# 2. Secondary Info Popup ("You can change this any time in Settings.")
screen welsh_language_notice():
    modal True
    zorder 201

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:
        vbox:
            xalign .5
            yalign .5
            spacing 30

            label _("Gallwch newid hyn unrhyw bryd yn y Gosodiadau.\nYou can change this any time in Settings."):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5

                textbutton _("Iawn / OK"):
                    action Hide("welsh_language_notice")

# 3. Settings Screen Language Toggle (so Settings actually lets them switch!)
style welsh_lang_button is radio_button:
    properties gui.button_properties("radio_button")
    left_padding 36
    top_padding 6
    bottom_padding 6
    hover_sound gui.hover_sound
    activate_sound gui.button_sound

style welsh_lang_button_text is radio_button_text:
    properties gui.button_text_properties("radio_button")
    font "gui/font/Aller_Rg.ttf"
    size 20
    color "#555555"
    hover_color "#ff66aa"
    selected_color "#bb5599"
    outlines []

style welsh_lang_label_text is pref_label_text:
    font "gui/font/RifficFree-Bold.ttf"
    size 24
    color "#ffffff"
    outlines [(2, "#bb5599", 0, 0)]

screen welsh_ui_overlays():
    zorder 100
    if renpy.get_screen("main_menu") and not welsh_prompt_shown:
        timer 0.05 action Show("welsh_language_prompt")

    if renpy.get_screen("preferences"):
        frame:
            background None
            xpos 860
            ypos 555
            vbox:
                spacing 6
                text _("Iaith / Language") style "welsh_lang_label_text"
                hbox:
                    spacing 16
                    textbutton "English":
                        style "welsh_lang_button"
                        text_style "welsh_lang_button_text"
                        action Language(None)
                    textbutton "Cymraeg":
                        style "welsh_lang_button"
                        text_style "welsh_lang_button_text"
                        action Language("welsh")

init python:
    if "welsh_ui_overlays" not in config.overlay_screens:
        config.overlay_screens.append("welsh_ui_overlays")


