# Welsh Handwriting Diacritics (Dialogue + Poems), Startup Prompt & Settings Toggle

init python:
    WELSH_CIRCUMFLEX_MAP = {
        "â": "a", "ê": "e", "î": "i", "ô": "o", "û": "u", "ŵ": "w", "ŷ": "y",
        "Â": "A", "Ê": "E", "Î": "I", "Ô": "O", "Û": "U", "Ŵ": "W", "Ŷ": "Y",
    }

    WELSH_DIAERESIS_MAP = {
        "ä": "a", "ë": "e", "ï": "i", "ö": "o", "ü": "u", "ẅ": "w", "ÿ": "y",
        "Ä": "A", "Ë": "E", "Ï": "I", "Ö": "O", "Ü": "U", "Ẅ": "W", "Ÿ": "Y",
    }

    # Renders the font's own '^' floating above the base letter in the character's handwriting
    def welsh_hat_tag(tag, argument, contents):
        result = []
        for kind, text in contents:
            if kind == renpy.TEXT_TEXT:
                for ch in text:
                    is_upper = ch.isupper()
                    y_offset = -12 if is_upper else -7
                    result.append((renpy.TEXT_TAG, "size=-4"))
                    result.append((renpy.TEXT_TAG, "ypos={}".format(y_offset)))
                    result.append((renpy.TEXT_TEXT, "^"))
                    result.append((renpy.TEXT_TAG, "/ypos"))
                    result.append((renpy.TEXT_TAG, "/size"))
                    result.append((renpy.TEXT_TAG, "space=-9"))
                    result.append((renpy.TEXT_TEXT, ch))
            else:
                result.append((kind, text))
        return result

    # Renders the font's own '..' floating above the base letter (for words like mwncïod)
    def welsh_dots_tag(tag, argument, contents):
        result = []
        for kind, text in contents:
            if kind == renpy.TEXT_TEXT:
                for ch in text:
                    is_upper = ch.isupper()
                    y_offset = -14 if is_upper else -9
                    result.append((renpy.TEXT_TAG, "size=-5"))
                    result.append((renpy.TEXT_TAG, "ypos={}".format(y_offset)))
                    result.append((renpy.TEXT_TEXT, ".."))
                    result.append((renpy.TEXT_TAG, "/ypos"))
                    result.append((renpy.TEXT_TAG, "/size"))
                    result.append((renpy.TEXT_TAG, "space=-8"))
                    result.append((renpy.TEXT_TEXT, ch))
            else:
                result.append((kind, text))
        return result

    config.custom_text_tags["hat"] = welsh_hat_tag
    config.custom_text_tags["dots"] = welsh_dots_tag

    # Global text filter: catches dialogue, choices, AND screen poem text automatically
    _old_replace_text = config.replace_text

    def inject_welsh_diacritics(s):
        if _old_replace_text:
            s = _old_replace_text(s)
        if _preferences.language != "welsh" or not s:
            return s
        out = []
        for ch in s:
            if ch in WELSH_CIRCUMFLEX_MAP:
                out.append("{hat}" + WELSH_CIRCUMFLEX_MAP[ch] + "{/hat}")
            elif ch in WELSH_DIAERESIS_MAP:
                out.append("{dots}" + WELSH_DIAERESIS_MAP[ch] + "{/dots}")
            else:
                out.append(ch)
        return "".join(out)

    config.replace_text = inject_welsh_diacritics

    if "welsh_ui_overlays" not in config.overlay_screens:
        config.overlay_screens.append("welsh_ui_overlays")

# Keep each girl's original handwriting font intact (plus extra line spacing for tall accents)
translate welsh style sayori_text:
    font "gui/font/s1.ttf"
    line_spacing 4

translate welsh style natsuki_text:
    font "gui/font/n1.ttf"
    line_spacing 4

translate welsh style yuri_text:
    font "gui/font/y1.ttf"
    line_spacing 4

translate welsh style monika_text:
    font "gui/font/m1.ttf"
    line_spacing 4

default persistent.welsh_prompt_shown = False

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
                        SetField(persistent, "welsh_prompt_shown", True),
                        Hide("welsh_language_prompt"),
                        Language("welsh"),
                        Show("welsh_language_notice")
                    ]

                textbutton _("Na / No"):
                    action [
                        SetField(persistent, "welsh_prompt_shown", True),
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

# 3. Settings Screen Language Toggle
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
    if renpy.get_screen("main_menu") and not persistent.welsh_prompt_shown:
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


