"""Auto-generated template for quantum-walk.

Migrated to four-axis model. QASM inlined so the sandbox (no file/network
access) can execute it without reading circuit.qasm at runtime.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\n// Discrete quantum walk on 4-cycle: 2 steps\n// q[0]: Hadamard coin, q[1]: position LSB, q[2]: position MSB\nqreg q[3];\ncreg c[2];\n// Initialize: position |00>, coin |+>\nh q[0];\n// --- Walk step 1 ---\n// Coin flip (Hadamard)\nh q[0];\n// Conditional right shift (coin=|1>): increment position mod 4\nccx q[0],q[1],q[2];\ncx q[0],q[1];\n// Conditional left shift (coin=|0>): decrement position mod 4\nx q[0];\ncx q[0],q[1];\nccx q[0],q[1],q[2];\nx q[0];\n// --- Walk step 2 ---\nh q[0];\nccx q[0],q[1],q[2];\ncx q[0],q[1];\nx q[0];\ncx q[0],q[1];\nccx q[0],q[1],q[2];\nx q[0];\n// Measure position\nmeasure q[1] -> c[0];\nmeasure q[2] -> c[1];\n"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
