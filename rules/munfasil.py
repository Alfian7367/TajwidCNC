from dfa import DFA

ALPHABET = {"M", "H", "S", "C", "E"}


def build_munfasil_dfa():
    states = {"q0", "q1", "q2", "q_accept"}
    start_state = "q0"
    accept_states = {"q_accept"}

    transitions = {
        # q0: Scanning for a Mad letter
        ("q0", "M"): "q1",
        ("q0", "H"): "q0",
        ("q0", "S"): "q0",
        ("q0", "C"): "q0",
        ("q0", "E"): "q0",

        # q1: Saw Mad letter ('M'), waiting for word boundary ('S')
        ("q1", "S"): "q2",
        ("q1", "M"): "q1",      # Consecutive Mad -> restart from latest M
        ("q1", "H"): "q0",      # No space (Muttasil case, not Munfasil)
        ("q1", "C"): "q0",
        ("q1", "E"): "q0",

        # q2: Saw 'M' then 'S', checking for Hamzah ('H') at start of next word
        ("q2", "H"): "q_accept",
        ("q2", "M"): "q1",      # Next word starts with M (edge case)
        ("q2", "S"): "q0",      # Multiple spaces -> reset
        ("q2", "C"): "q0",
        ("q2", "E"): "q0",

        # F q_accept: Rule matched; stay in accept state for remaining tokens
        ("q_accept", "M"): "q_accept",
        ("q_accept", "H"): "q_accept",
        ("q_accept", "S"): "q_accept",
        ("q_accept", "C"): "q_accept",
        ("q_accept", "E"): "q_accept",
    }

    return DFA(
        name="Mad Jaiz Munfasil",
        states=states,
        alphabet=ALPHABET,
        transitions=transitions,
        start_state=start_state,
        accept_states=accept_states,
    )