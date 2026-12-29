# Welsh Font Overrides & Native-Styled Language Selector (Cymraeg / English)

translate welsh style sayori_text:
    font "tl/welsh/fonts/s1_welsh.ttf"

translate welsh style natsuki_text:
    font "tl/welsh/fonts/n1_welsh.ttf"

translate welsh style yuri_text:
    font "tl/welsh/fonts/y1_welsh.ttf"

translate welsh style monika_text:
    font "tl/welsh/fonts/m1_welsh.ttf"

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

style welsh_lang_label is pref_label:
    properties gui.text_properties("pref_label")

style welsh_lang_label_text is pref_label_text:
    font "gui/font/RifficFree-Bold.ttf"
    size 24
    color "#ffffff"
    outlines [(2, "#bb5599", 0, 0)]

screen welsh_language_bar():
    zorder 100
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
    if "welsh_language_bar" not in config.overlay_screens:
        config.overlay_screens.append("welsh_language_bar")
