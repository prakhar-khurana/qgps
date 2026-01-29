# Position-Based Quantum Cryptography (PBQC) Simulator

## 1. Executive Summary

**Project Type:** Physics-Based Security Simulation  

This project implements a simulator for **Position-Based Quantum Cryptography (PBQC)**, a cryptographic paradigm that authenticates a user's *geographic location* using the fundamental laws of physics rather than computational hardness.

Unlike classical cryptographic systems that rely on *what you know* or *what you have*, PBQC relies on **where you are**. The security of the protocol is derived from two immutable physical constraints:

- The **No-Cloning Theorem** of Quantum Mechanics
- The **Speed of Light Limit** imposed by Special Relativity

The simulator models spacetime-constrained communication, quantum state transmission, and adversarial interception attempts to demonstrate why location spoofing becomes infeasible under these constraints.

---

## 2. Theoretical Foundation

The security guarantees of PBQC rest on two fundamental physical principles.

### 2.1 Special Relativity

Information cannot propagate faster than the speed of light:

\[
v \leq c
\]

This introduces unavoidable communication delays based on spatial separation.

### 2.2 No-Cloning Theorem

An arbitrary unknown quantum state cannot be perfectly copied. As a result:

- An intercepted quantum state cannot be duplicated
- Measurement destroys the original state
- Deferred measurement without full information introduces randomness

Together, these principles prevent distributed adversaries from coordinating fast enough to fake a geographic position.

---

## 3. Protocol Overview — The Navigational Protocol

### Participants

- **Verifiers**: \( V_0, V_1 \) — Trusted nodes at known locations  
- **Prover**: \( P \) — Node attempting to prove its geographic position  
- **Adversaries**: \( A_0, A_1 \) — Malicious nodes attempting a man-in-the-middle attack  

### Protocol Steps

1. **Quantum Challenge**  
   \( V_0 \) sends a single-qubit quantum state \( |\psi\rangle \) toward position \( P \).

2. **Classical Instruction**  
   Simultaneously, \( V_1 \) sends a classical bit \( x \) specifying the measurement basis.

3. **Spacetime Constraint**  
   The quantum state and classical instruction are timed to arrive at \( P \) *simultaneously*.

4. **Immediate Measurement**  
   Upon receiving both signals, \( P \) measures \( |\psi\rangle \) using basis \( x \).

5. **Response Verification**  
   \( P \) returns the measurement result to the verifiers.  
   Correct and timely responses authenticate the prover’s location.

---

## 4. System Architecture

The simulator is structured into three layers.

---

### 4.1 Spacetime Engine (Physics Layer)

This layer enforces relativistic constraints that do not exist in standard software systems.

#### Key Concepts

- Continuous 1D or 2D spatial grid
- Finite signal propagation speed
- Time-based delivery of messages

#### Core Logic

```text
Arrival_Time = Current_Time + (Distance / c)