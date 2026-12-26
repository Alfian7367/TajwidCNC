# Core Arabic (Harakat) Tokenizer
FATHA = "\u064E"
DAMMA = "\u064F"
KASRA = "\u0650"
SHADDA = "\u0651"
SUKUN = "\u0652"
MADDAH = "\u0653"

VOWELS = {FATHA, DAMMA, KASRA, "\u064B", "\u064C", "\u064D"}
ALL_DIACRITICS = set(VOWELS) | {SHADDA, SUKUN, MADDAH}
HAMZAH_CHARS = {"ء", "أ", "إ", "ؤ", "ئ"}


def group_units(text):
    # Groups each base character with its trailing diacritics: [(char, set_of_diacritics), ...]
    units = []
    for ch in text.strip():
        if ch in ALL_DIACRITICS:
            if units:
                units[-1][1].add(ch)
        else:
            units.append((ch, set()))
    return units


def tokenize(text):
    # Converts vocalized Arabic text into tokens from Sigma = {'M', 'H', 'S', 'C', 'E'}
    units = group_units(text)
    tokens = []

    for i, (char, marks) in enumerate(units):
        if char.isspace():
            tokens.append("S")
            continue

        if char in HAMZAH_CHARS:
            tokens.append("H")
            continue

        # Check if this character is a Mad letter (must carry no vowel or shadda)
        prev_marks = units[i - 1][1] if i > 0 else set()
        is_unvowelled = not (marks & (VOWELS | {SHADDA}))

        if is_unvowelled and (
            (char in {"ا", "ى"} and FATHA in prev_marks)
            or (char == "و" and DAMMA in prev_marks)
            or (char == "ي" and KASRA in prev_marks)
        ):
            tokens.append("M")
        else:
            tokens.append("C")

    tokens.append("E")  # End of verse / Waqaf marker
    return tokens