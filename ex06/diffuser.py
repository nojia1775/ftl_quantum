from qiskit import QuantumCircuit
from z_or import z_or

def diffuser(num_qubits: int) -> QuantumCircuit:
    if num_qubits <= 1:
        raise ValueError("Error: the circuit must contain 2 or more qubits")
    
    qc = QuantumCircuit(num_qubits)

    qc.h(list(range(num_qubits)))
    qc.compose(z_or(num_qubits), inplace=True)
    qc.h(list(range(num_qubits)))

    return qc