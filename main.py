from physics import Agent, SimulationWorld
from quantum import QuantumState
import math 
class QAgent(Agent):

    def __init__(self, name, x, y):
        super().__init__(name, x, y)
        self.memory={}

    def receive(self, message, time):
        super().receive(message, time)
        
        msg_type = message['type']
        payload = message['payload']

        if msg_type == "quantum":
            self.memory['qubit'] = payload
        elif msg_type == "classical":
            self.memory["basis"] = payload
        
        if 'qubit' in self.memory and 'basis' in self.memory:
            self._perform_measurement()


    def _perform_measurement(self):
        qubit = self.memory['qubit']
        basis = self.memory['basis']

        result = qubit.measure(basis)

        print(result)
        print(f"\n\033[96m[ACTION] {self.name} measured {qubit} in {basis} - basis --> Result: {result}\033[0m")
        self.memory={}

print("--- INITIALIZING MODULAR SIMULATION ---")
world = SimulationWorld(speed_of_light=1.0)

# Note: We use QuantumAgent for the Prover, but standard Agents for Verifiers are fine
# (unless Verifiers need to receive signals too)
v0 = Agent("Verifier_0", x=0, y=0)
v1 = Agent("Verifier_1", x=10, y=0)
prover = QAgent("Prover", x=5, y=5) 

world.add_agent(v0)
world.add_agent(v1)
world.add_agent(prover)

print("\n--- SENDING REAL QUBITS ---")

# Create a Real Qubit Object from our new module
qubit = QuantumState(basis='Z', bit=1) # This is |1>

# Send the objects
s1= world.send_signal("Verifier_0", "Prover", payload=qubit, payload_type="quantum")
s2 = world.send_signal("Verifier_1", "Prover", payload="Z", payload_type="classical")
    

print("\n--- STARTING TRANSMISSION ---")

# Initiate transmission: Verifiers send synchronized challenges.
# Signal 1: Quantum State (Qubit)
# Signal 2: Classical Instruction (Basis Selection)

print("\n--- PROCESSING EVENT LOOP ---")
# Advance time sufficiently to allow signals to cover the Euclidean distance (~7.07 units)
for i in range(math.ceil(s1["arrival_time"])+3):
    print(f"Time: {world.time:.1f}")
    world.tick(1.0)

print("\n--- VALIDATING GEOMETRY ---")

# Verify that the Prover received both signals at the exact same timestep.
# Floating point comparison requires a small epsilon threshold.
diff = abs(s1['arrival_time'] - s2['arrival_time'])

if diff < 0.0001: 
    print(f"SUCCESS: Perfect Simultaneous Arrival. Time Difference: {diff}")
else:
    print(f"FAILURE: Timing Mismatch detected! Diff: {diff}")