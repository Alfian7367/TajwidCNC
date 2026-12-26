from tokenizer import tokenize
# from rules.muttasil import build_muttasil_dfa
from rules.munfasil import build_munfasil_dfa
# from rules.aridh import build_aridh_dfa

def main():
    automata = [
        # build_muttasil_dfa(),
        build_munfasil_dfa(),
        # build_aridh_dfa(),
    ]

    samples = [
        "بِمَا أُنزِلَ",       # Munfasil: positive (M -> S -> H)
        "فِي أَنفُسِكُمْ",     # Munfasil: positive (M -> S -> H)
        "جَاءَ",              # Muttasil: should be False for Munfasil
        "الْعَالَمِينَ",       # Aridh: should be False for Munfasil
        "قَالَ",              # Mad Asli: should be False for Munfasil
        "مِنْ بَعْدِ",        # No Mad + space: should be False for Munfasil
    ]

    for text in samples:
        tokens = tokenize(text)
        print(f"\nInput: {text}  -->  Tokens: {tokens}")
        for dfa in automata:
            dfa.run(tokens, trace=True)

if __name__ == "__main__":
    main()