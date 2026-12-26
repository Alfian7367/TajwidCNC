class DFA:
    def __init__(self, name, states, alphabet, transitions, start_state, accept_states):
        self.name = name
        self.states = states                # Q
        self.alphabet = alphabet            # Sigma
        self.transitions = transitions      # delta: dict of (state, symbol) -> next_state
        self.start_state = start_state      # q0
        self.accept_states = accept_states  # F

    def run(self, tokens, trace=False):
        current_state = self.start_state
        history = [current_state]

        for symbol in tokens:
            if symbol not in self.alphabet:
                raise ValueError(f"Symbol '{symbol}' not in alphabet {self.alphabet}")
            current_state = self.transitions[(current_state, symbol)]
            history.append(f"--({symbol})--> {current_state}")

        accepted = current_state in self.accept_states
        if trace:
            print(f"[{self.name}] {' '.join(history)} | Accepted: {accepted}")
        return accepted