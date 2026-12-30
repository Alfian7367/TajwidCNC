"""DFA for detecting Mad Aridh Lissukun (M-C-E pattern).

Project token meanings:
    M = a Mad letter recognized by tokenizer.py
    C = another Arabic character (non-Mad, non-Hamzah)
    E = end-of-input / stopping point (waqf marker)
    H = Hamzah
    S = word boundary (space)

The detector accepts when a Mad letter is immediately followed by a
final non-Mad character and then E. In this project, E is appended by
 tokenizer.py to the end of the supplied text, so the input should end
at the word where the reciter stops.
"""

from dfa import DFA

ALPHABET = {"M", "H", "S", "C", "E"}


def build_aridh_dfa():
    """Build a DFA that accepts the token pattern M -> C -> E."""
    states = {"q0", "q1", "q2", "q_accept"}
    start_state = "q0"
    accept_states = {"q_accept"}

    transitions = {
        # q0: Search for a Mad letter.
        ("q0", "M"): "q1",
        ("q0", "H"): "q0",
        ("q0", "S"): "q0",
        ("q0", "C"): "q0",
        ("q0", "E"): "q0",

        # q1: A Mad letter was found; look for the final character C.
        ("q1", "M"): "q1",       # A newer Mad letter may start the pattern.
        ("q1", "C"): "q2",
        ("q1", "H"): "q0",
        ("q1", "S"): "q0",
        ("q1", "E"): "q0",

        # q2: M-C found; it is valid only if the next symbol is end/waqf.
        ("q2", "E"): "q_accept",
        ("q2", "M"): "q1",
        ("q2", "H"): "q0",
        ("q2", "S"): "q0",
        ("q2", "C"): "q0",

        # q_accept: The required M-C-E sequence has been detected.
        ("q_accept", "M"): "q_accept",
        ("q_accept", "H"): "q_accept",
        ("q_accept", "S"): "q_accept",
        ("q_accept", "C"): "q_accept",
        ("q_accept", "E"): "q_accept",
    }

    return DFA(
        name="Mad Aridh Lissukun",
        states=states,
        alphabet=ALPHABET,
        transitions=transitions,
        start_state=start_state,
        accept_states=accept_states,
    )
