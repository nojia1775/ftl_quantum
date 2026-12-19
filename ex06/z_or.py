from qiskit import QuantumCircuit
from qiskit.circuit.library import ZGate, MCMTGate

def z_or(num_qubits: int) -> QuantumCircuit:
    if num_qubits <= 1:
        raise ValueError("Error: the circuit must have 2 or more qubits")

    qc = QuantumCircuit(num_qubits)

    qc.x(list(range(num_qubits)))
    qc.compose(MCMTGate(ZGate(), num_qubits - 1, 1), inplace=True)
    qc.x(list(range(num_qubits)))

    return qc