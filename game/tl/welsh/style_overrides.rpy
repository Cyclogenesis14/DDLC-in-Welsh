# Welsh Font Overrides & Native Startup Language Prompt (Cymraeg / English)

translate welsh style sayori_text:
    font "tl/welsh/fonts/s1_welsh.ttf"

translate welsh style natsuki_text:
    font "tl/welsh/fonts/n1_welsh.ttf"

translate welsh style yuri_text:
    font "tl/welsh/fonts/y1_welsh.ttf"

translate welsh style monika_text:
    font "tl/welsh/fonts/m1_welsh.ttf"

default welsh_prompt_shown = False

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
                    action [SetVariable("welsh_prompt_shown", True), Hide("welsh_language_prompt"), Language("welsh")]

                textbutton _("Na / No"):
                    action [SetVariable("welsh_prompt_shown", True), Hide("welsh_language_prompt"), Language(None)]

screen welsh_startup_trigger():
    if renpy.get_screen("main_menu") and not welsh_prompt_shown:
        timer 0.05 action Show("welsh_language_prompt")

init python:
    if "welsh_startup_trigger" not in config.overlay_screens:
        config.overlay_screens.append("welsh_startup_trigger")

