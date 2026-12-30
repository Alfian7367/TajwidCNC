"""DFA for detecting Mad Wajib Muttasil.

The rule is detected when a Mad letter (M) is immediately followed by
Hamzah (H) in the same word. The tokenizer represents spaces as S.
"""

from dfa import DFA

ALPHABET = {"M", "H", "S", "C", "E"}


def build_muttasil_dfa():
    states = {"q0", "q1", "q_accept"}
    start_state = "q0"
    accept_states = {"q_accept"}

    transitions = {
        # q0: Scan until a Mad letter is found.
        ("q0", "M"): "q1",
        ("q0", "H"): "q0",
        ("q0", "S"): "q0",
        ("q0", "C"): "q0",
        ("q0", "E"): "q0",

        # q1: A Mad letter was found; the next token must be Hamzah.
        ("q1", "H"): "q_accept",
        ("q1", "M"): "q1",  # Keep the newest possible Mad letter.
        ("q1", "S"): "q0",  # A word boundary means it is not Muttasil.
        ("q1", "C"): "q0",  # Another letter intervened.
        ("q1", "E"): "q0",  # End of input before Hamzah.

        # q_accept: Once detected, remain accepting for the rest of the input.
        ("q_accept", "M"): "q_accept",
        ("q_accept", "H"): "q_accept",
        ("q_accept", "S"): "q_accept",
        ("q_accept", "C"): "q_accept",
        ("q_accept", "E"): "q_accept",
    }

    return DFA(
        name="Mad Wajib Muttasil",
        states=states,
        alphabet=ALPHABET,
        transitions=transitions,
        start_state=start_state,
        accept_states=accept_states,
    )
