"""Run all three Tajwid DFA detectors on sample Arabic text."""

from tokenizer import tokenize
from rules.muttasil import build_muttasil_dfa
from rules.munfasil import build_munfasil_dfa
from rules.aridh import build_aridh_dfa


def main():
    automata = [
        build_muttasil_dfa(),
        build_munfasil_dfa(),
        build_aridh_dfa(),
    ]

    # Each sample is supplied as a complete reading unit. For Aridh Lissukun,
    # the final E token represents stopping (waqf) at the end of that text.
    samples = [
        "جَاءَ",               # Muttasil: M -> H in the same word
        "السَّمَاءِ",          # Muttasil: M -> H in the same word
        "بِمَا أُنزِلَ",       # Munfasil: M -> S -> H
        "فِي أَنفُسِكُمْ",     # Munfasil: M -> S -> H
        "الْعَالَمِينَ",       # Aridh: final M -> C -> E (stop here)
        "الرَّحِيمِ",          # Aridh: final M -> C -> E (stop here)
        "قَالَ",               # Aridh when stopping on the word
        "مِنْ بَعْدِ",         # Negative control: no Mad-letter pattern
        "قَالَ مِنْ بَعْدِ",   # Continue after قَالَ; no stop at that word
    ]

    for text in samples:
        tokens = tokenize(text)
        print(f"\nInput: {text}  -->  Tokens: {tokens}")
        for dfa in automata:
            dfa.run(tokens, trace=True)


if __name__ == "__main__":
    main()
