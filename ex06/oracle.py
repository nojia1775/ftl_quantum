from qiskit import QuantumCircuit
from qiskit.circuit.library import ZGate, MCMTGate

def oracle(marked_state: str) -> QuantumCircuit:
    num_qubits = len(marked_state)

    zero_indices = [index for index in range(num_qubits) if marked_state[index] == '0']
    rev_zero_indices = zero_indices[::-1]

    qc = QuantumCircuit(num_qubits)

    if rev_zero_indices:
        qc.x(rev_zero_indices)

    qc.compose(MCMTGate(ZGate(), num_qubits - 1, 1), inplace=True)

    if rev_zero_indices:
        qc.x(rev_zero_indices)

    return qc

def subject_oracle() -> QuantumCircuit:
    qc = QuantumCircuit(3)
    qc.h(2)
    qc.mcx([0, 1], 2)
    qc.h(2)
    return qc