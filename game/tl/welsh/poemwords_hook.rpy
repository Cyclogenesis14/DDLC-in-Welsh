# Self-contained Welsh poem wordbank hook (no edits to script-poemgame.rpy needed!)

init 5 python:
    def load_active_poemwords():
        # Choose Welsh wordbank when Cymraeg is selected, otherwise default to English
        if _preferences.language == "welsh" and renpy.loadable("tl/welsh/poemwords.txt"):
            word_path = "tl/welsh/poemwords.txt"
        else:
            word_path = "poemwords.txt"

        words = []
        with renpy.file(word_path) as wordfile:
            for raw_line in wordfile:
                line = raw_line.decode("utf-8").strip()
                # Ignore empty lines and '#' comments
                if not line or line.startswith("#"):
                    continue
                splits = line.split(",")
                if len(splits) == 4:
                    words.append(
                        PoemWord(splits[0], float(splits[1]), float(splits[2]), float(splits[3]))
                    )
        return words

    def welsh_poem_label_callback(name, abnormal):
        # Automatically refresh full_wordlist right before the poem minigame starts
        if name == "poem":
            global full_wordlist
            full_wordlist = load_active_poemwords()

    # Register the callback so Ren'Py runs it automatically on every label jump
    config.label_callbacks.append(welsh_poem_label_callback)
