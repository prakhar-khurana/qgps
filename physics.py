import math


class Agent:
    """
    Represents a network node (Verifier or Prover) in 2D Euclidean space.
    """
    def __init__(self, name, x, y):
        self.name = name
        # 2D Position tuple (x, y). 
        # Creation of prover and verifier agent points
        # Consider the verifiers to be stationary points for now that are equidistant from the prover
        # in reality these points will be of satellites moving at relativistic speeds       
        self.position = (x, y) 
        self.inbox = [] 

    def receive(self, message, time):
        print("here")
        print(f"[{time:.2f}] \033[92m{self.name} received: {message['payload']}\033[0m from {message['sender']}")
        self.inbox.append(message)

class SimulationWorld:
    """
    Manages the physics constraints (Speed of Light), 2D geometry, and the discrete event loop.
    """
    def __init__(self, speed_of_light=1.0):
        self.c = speed_of_light
        self.time = 0.0
        self.agents = {}
        # Priority queue data type for signals currently in transit.
        self.transit_queue = [] 

    def add_agent(self, agent):
        self.agents[agent.name] = agent
        print(f"Agent {agent.name} registered at coordinates {agent.position}")

    def send_signal(self, sender_name, target_name, payload, payload_type="classical"):
        sender = self.agents[sender_name]
        target = self.agents[target_name]
        
        # Calculate Euclidean Distance in 2D space
        # Formula: dist = sqrt((x2 - x1)^2 + (y2 - y1)^2)
        dx = sender.position[0] - target.position[0]
        dy = sender.position[1] - target.position[1]
        distance = math.sqrt(dx**2 + dy**2)
        
        # Determine arrival time based on c (Speed of Light)
        # Latency is strictly enforced here.
        travel_time = distance / self.c
        arrival_time = self.time + travel_time
        
        signal = {
            'sender': sender_name,
            'target': target_name,
            'payload': payload,
            'type': payload_type,
            'arrival_time': arrival_time
        }
        
        self.transit_queue.append(signal)
        print(f"[{self.time:.2f}] {sender_name} transmitted '{payload}' -> {target_name}. Dist: {distance:.2f}. ETA: {arrival_time:.2f}")
        
        # Return signal object to allow for verification of timing properties
        return signal

    def tick(self, steps=1.0):
        """
        Advances the global simulation clock and processes signal arrivals.
        """
        self.time += steps
        
        # Iterate over a copy of the queue to safely remove arrived signals

        #print(f"------debug------------{self.time}\t{self.transit_queue}")
        for signal in self.transit_queue[:]:
            if self.time >= signal['arrival_time']:
                target_agent = self.agents[signal['target']]
                target_agent.receive(signal, self.time)
                self.transit_queue.remove(signal)

# --- EXECUTION DRIVER (2D CONFIGURATION) ---

# print("--- INITIALIZING 2D SIMULATION ---")
# world = SimulationWorld(speed_of_light=1.0)

# # Initialize Network Agents in a Geometric Triangle
# # V0 and V1 are positioned at base points.
# # Prover is positioned at the apex to ensure equidistant signal paths.
# v0 = Agent("Verifier_0", x=5, y=16)
# v1 = Agent("Verifier_1", x=16, y=5)
# prover = Agent("Prover", x=0, y=0) 

# world.add_agent(v0)
# world.add_agent(v1)
# world.add_agent(prover)

# print("\n--- STARTING TRANSMISSION ---")

# # Initiate transmission: Verifiers send synchronized challenges.
# # Signal 1: Quantum State (Qubit)
# # Signal 2: Classical Instruction (Basis Selection)
# s1 = world.send_signal("Verifier_0", "Prover", "Qubit_Psi")
# s2 = world.send_signal("Verifier_1", "Prover", "Basis_X")

# print("\n--- PROCESSING EVENT LOOP ---")
# # Advance time sufficiently to allow signals to cover the Euclidean distance (~7.07 units)
# for i in range(math.ceil(s1["arrival_time"])+3):
#     print(f"Time: {world.time:.1f}")
#     world.tick(1.0)

# print("\n--- VALIDATING GEOMETRY ---")

# # Verify that the Prover received both signals at the exact same timestep.
# # Floating point comparison requires a small epsilon threshold.
# diff = abs(s1['arrival_time'] - s2['arrival_time'])

# if diff < 0.0001: 
#     print(f"SUCCESS: Perfect Simultaneous Arrival. Time Difference: {diff}")
# else:
#     print(f"FAILURE: Timing Mismatch detected! Diff: {diff}")