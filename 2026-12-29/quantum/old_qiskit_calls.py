"""Check which old Qiskit lines still work on the version you have installed."""
import qiskit

CHECKS = [
    ("execute", "from qiskit import execute", "transpile() + backend.run()"),
    ("Aer", "from qiskit import Aer", "from qiskit_aer import Aer"),
    ("BasicAer", "from qiskit import BasicAer",
     "from qiskit.providers.basic_provider import BasicSimulator"),
    ("IBMQ", "from qiskit import IBMQ", "qiskit_ibm_runtime.QiskitRuntimeService"),
    ("opflow", "from qiskit.opflow import X", "qiskit.quantum_info.SparsePauliOp"),
    ("QuantumInstance", "from qiskit.utils import QuantumInstance", "qiskit.primitives"),
    ("cnot", "from qiskit import QuantumCircuit; QuantumCircuit(2).cnot(0, 1)", "qc.cx(0, 1)"),
    ("u3", "from qiskit import QuantumCircuit; QuantumCircuit(1).u3(1, 1, 1, 0)", "qc.u(1, 1, 1, 0)"),
    ("bind_parameters", "from qiskit import QuantumCircuit; QuantumCircuit(1).bind_parameters({})",
     "qc.assign_parameters({})"),
    ("c_if", "from qiskit import QuantumCircuit; QuantumCircuit(1, 1).x(0).c_if(0, 1)",
     "with qc.if_test((qc.clbits[0], 1)):"),
    ("Sampler (V1)", "from qiskit.primitives import Sampler", "qiskit.primitives.StatevectorSampler"),
]


def main():
    print(f"Qiskit {qiskit.__version__}\n")
    broken = 0
    for name, code, replacement in CHECKS:
        try:
            exec(code, {})
            print(f"  works  {name}")
        except (ImportError, AttributeError) as error:
            broken += 1
            print(f"  FAILS  {name:<16} {type(error).__name__:<20} use: {replacement}")
    print(f"\n{broken} of {len(CHECKS)} old lines fail on this version.")


if __name__ == "__main__":
    main()
