# Welsh Font Fallbacks, Startup Language Prompt & Settings Toggle
# Cymraeg / English

init python:

    def make_welsh_font(base_font):
        # Older Ren'Py builds without FontGroup use Aller for Welsh text.
        try:
            FontGroup
        except NameError:
            return "gui/font/Aller_Rg.ttf"

        return (
            FontGroup()
            .add(base_font, 0x0000, 0x007F)
            .add("gui/font/Aller_Rg.ttf", 0x0080, 0x1EFF)
            .add(base_font, 0x0000, 0xFFFF)
        )

    # Ren'Py 6.99 hides overlay screens in menus, so show ours
    # at the start of each interaction instead.
    def show_welsh_ui():
        if not renpy.get_screen("welsh_ui_overlays"):
            renpy.show_screen("welsh_ui_overlays")

    config.interact_callbacks.append(show_welsh_ui)


# Welsh character dialogue fonts.

translate welsh style sayori_text:
    font make_welsh_font("gui/font/s1.ttf")

translate welsh style natsuki_text:
    font make_welsh_font("gui/font/n1.ttf")

translate welsh style yuri_text:
    font make_welsh_font("gui/font/y1.ttf")

translate welsh style monika_text:
    font make_welsh_font("gui/font/m1.ttf")


# 1. Initial startup language prompt.

screen welsh_language_prompt():

    modal True
    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:
        vbox:
            xalign 0.5
            yalign 0.5
            spacing 30

            label _("Hoffech chi chwarae yn y Gymraeg?\nWould you like to play in Welsh?"):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 100

                textbutton _("Ie / Yes"):
                    action [
                        SetField(persistent, "welsh_prompt_shown", True),
                        Hide("welsh_language_prompt"),
                        Show("welsh_language_notice"),
                        Language("welsh")
                    ]

                textbutton _("Na / No"):
                    action [
                        SetField(persistent, "welsh_prompt_shown", True),
                        Hide("welsh_language_prompt"),
                        Show("welsh_language_notice"),
                        Language(None)
                    ]


# 2. Secondary information popup.

screen welsh_language_notice():

    modal True
    zorder 201

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:
        vbox:
            xalign 0.5
            yalign 0.5
            spacing 30

            label _("Gallwch newid hyn unrhyw bryd yn y Gosodiadau.\nYou can change this any time in Settings."):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5

                textbutton _("Iawn / OK"):
                    action Hide("welsh_language_notice")


# 3. Settings screen language toggle.

style welsh_lang_button is radio_button:
    properties gui.button_properties("radio_button")
    left_padding 36
    top_padding 6
    bottom_padding 6

    # Inherit the original DDLC radio-button sounds.
    # Do not reference the undefined gui.button_sound.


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


# 4. Welsh interface overlay.

screen welsh_ui_overlays():

    zorder 100

    # Show the language prompt once on the main menu.
    if renpy.get_screen("main_menu") and not persistent.welsh_prompt_shown:
        timer 0.05 action Show("welsh_language_prompt")

    # Show the language selector in Preferences.
    if renpy.get_screen("preferences"):

        frame:
            background None
            xpos 860
            ypos 555

            vbox:
                spacing 6

                text _("Iaith / Language"):
                    style "welsh_lang_label_text"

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
