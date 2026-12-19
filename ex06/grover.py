from qiskit import QuantumCircuit
from oracle import oracle, subject_oracle
from diffuser import diffuser

def grover(marked_state: str) -> QuantumCircuit:
    num_qubits = len(marked_state)

    qc = QuantumCircuit(num_qubits)

    qc.compose(oracle(marked_state), inplace=True)
    qc.compose(diffuser(num_qubits), inplace=True)

    return qc

def subject_grover() -> QuantumCircuit:
    qc = QuantumCircuit(3)

    qc.compose(subject_oracle(), inplace=True)
    qc.compose(diffuser(3), inplace=True)

    return qc