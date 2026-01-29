import random 
class QuantumState:
    """Defines the behaviour of the Qubit under bb84"""

    def __init__(self, basis, bit):
        self.prep_basis=basis ##'Z or 'X
        self.bit=bit  ##0 or 1

    def measure(self, meas_basis):
        """Measures the qubit in the given basis and returns the outcome bit."""
        if self.prep_basis == meas_basis:
            return self.bit  # Deterministic outcome
        else:
            return random.choice([0, 1])  # Random outcome due to basis mismatch
        
    def __repr__(self):
        if self.prep_basis=="Z":
            return "|0>" if self.bit==0 else "|1>"
        else:
            return "|+>" if self.bit==0 else "|->"