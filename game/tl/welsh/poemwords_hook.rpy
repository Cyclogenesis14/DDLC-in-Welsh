# Welsh poem wordbank hook. Falls back safely to the game's original wordbank.

init 5 python:
    def load_active_poemwords():
        """Load a validated wordbank without allowing one bad row to crash the game."""
        welsh_path = "tl/welsh/poemwords.txt"
        default_path = "poemwords.txt"

        if _preferences.language == "welsh" and renpy.loadable(welsh_path):
            word_path = welsh_path
        else:
            word_path = default_path

        words = []
        try:
            with renpy.file(word_path) as wordfile:
                for line_number, raw_line in enumerate(wordfile, 1):
                    try:
                        if isinstance(raw_line, bytes):
                            line = raw_line.decode("utf-8-sig").strip()
                        else:
                            line = raw_line.strip()

                        if not line or line.startswith("#"):
                            continue

                        splits = [part.strip() for part in line.split(",")]
                        if len(splits) != 4 or not splits[0]:
                            renpy.log("Welsh poem wordbank: skipped malformed row %d" % line_number)
                            continue

                        try:
                            scores = [float(value) for value in splits[1:]]
                        except (TypeError, ValueError):
                            renpy.log("Welsh poem wordbank: skipped non-numeric row %d" % line_number)
                            continue

                        # Scores should be finite numbers; reject NaN and infinities.
                        if any(score != score or abs(score) == float("inf") for score in scores):
                            renpy.log("Welsh poem wordbank: skipped invalid score row %d" % line_number)
                            continue

                        words.append(PoemWord(splits[0], scores[0], scores[1], scores[2]))
                    except (UnicodeDecodeError, TypeError, ValueError, IndexError) as error:
                        renpy.log("Welsh poem wordbank: skipped row %d (%s)" % (line_number, error))
                        continue
        except (IOError, OSError, Exception) as error:
            renpy.log("Welsh poem wordbank could not be loaded (%s); using the game's defaults." % error)
            if word_path != default_path:
                try:
                    with renpy.file(default_path) as wordfile:
                        for raw_line in wordfile:
                            line = raw_line.decode("utf-8-sig").strip() if isinstance(raw_line, bytes) else raw_line.strip()
                            if not line or line.startswith("#"):
                                continue
                            splits = [part.strip() for part in line.split(",")]
                            if len(splits) != 4 or not splits[0]:
                                continue
                            try:
                                scores = [float(value) for value in splits[1:]]
                                if any(score != score or abs(score) == float("inf") for score in scores):
                                    continue
                                words.append(PoemWord(splits[0], scores[0], scores[1], scores[2]))
                            except (TypeError, ValueError):
                                continue
                except Exception as fallback_error:
                    renpy.log("Default poem wordbank also failed to load (%s)." % fallback_error)

        return words

    def welsh_poem_label_callback(name, abnormal):
        # Refresh immediately before the poem minigame starts.
        if name == "poem":
            loaded_words = load_active_poemwords()
            if loaded_words:
                store.full_wordlist = loaded_words
            else:
                renpy.log("Poem wordbank is empty; retaining the game's existing word list.")

    # Safely detect the available Ren'Py callback API.
    _label_callbacks = None

    try:
        _label_callbacks = config.label_callbacks
    except Exception:
        pass

    if _label_callbacks is not None:

        if welsh_poem_label_callback not in _label_callbacks:
            _label_callbacks.append(welsh_poem_label_callback)

    else:

        try:
            _previous_label_callback = config.label_callback
        except Exception:
            _previous_label_callback = None

        def _combined_welsh_label_callback(name, abnormal):
            if _previous_label_callback is not None:
                _previous_label_callback(name, abnormal)

            welsh_poem_label_callback(name, abnormal)

        try:
            config.label_callback = _combined_welsh_label_callback
        except Exception as error:
            renpy.log(
                "Welsh poem callback registration failed: %s"
                % error
            )
