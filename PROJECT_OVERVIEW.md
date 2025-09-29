# Quantum Subset Sum Project

## Overview
This project implements a quantum algorithm to solve the classic subset sum problem using Qiskit. The subset sum problem asks: given a set of numbers, can you find a subset whose sum equals a target value?

For example, given numbers `[5, 7, 8, 9, 1]` and target sum `16`, the algorithm finds subsets like `[7, 9]` and `[7, 8, 1]` that both sum to 16.

## Detailed Algorithm Workflow

### Step 1: Problem Setup and Initialization
- **Input**: A list of values and a target sum
- **Quantum Registers Created**:
  - **Sum Qubits**: Store the calculated subset sums (size = log₂(total sum) + 1)
  - **Index Qubits**: Track which values are included in each subset (one per input value + target)
  - **Grover Output**: Single ancilla qubit for amplitude amplification
- **Classical Register**: For measuring the final results

### Step 2: Value Normalization and Encoding
1. **Normalization**: All values (including target sum) are normalized to be between 0 and 1
   ```
   normalized_value = value / sum_of_all_values
   ```
2. **Phase Encoding**: Each normalized value is encoded into quantum phases using controlled phase gates
   - For each value, apply controlled phase rotations on sum qubits
   - **Key Insight**: Target sum is encoded as *negative* phase, so when a subset equals the target, the phases cancel out (sum = 0)

### Step 3: Quantum Phase Estimation (QPE)
1. **Superposition**: Put all sum and index qubits in superposition using Hadamard gates
2. **Phase Encoding**: Apply controlled phase gates to encode each value's contribution
3. **Inverse QFT**: Apply inverse quantum Fourier transform to bring subset sums out of frequency domain
   
   **Result**: A quantum state representing all possible subset sums in superposition

### Step 4: Grover's Amplitude Amplification Loop
The algorithm runs √(2ⁿ) iterations where n = number of values:

#### Oracle Function
- **Purpose**: Mark solution states (subsets that sum to target)
- **Method**: 
  - Check if all sum qubits are |0⟩ (due to negative target encoding)
  - Use multi-controlled X gates (MCX) to flip the Grover ancilla for solution states
  - Filter out trivial all-zero states
- **Result**: Solution states get marked with negative amplitude

#### Diffuser Function  
- **Purpose**: Amplify marked states, diminish unmarked states
- **Method**:
  1. Invert the QPE encoding
  2. Apply inversion about average using MCX gates
  3. Reapply QPE encoding
- **Result**: Solution amplitudes increase, non-solution amplitudes decrease

### Step 5: Measurement and Post-Processing
1. **Measurement**: Measure index qubits to determine which values are in each subset
2. **State Decoding**: Convert binary measurement results back to actual subsets
3. **Verification**: Check that decoded subsets actually sum to target value
4. **Probability Ranking**: Sort results by measurement probability (highest first)

### Step 6: Output
Return list of valid subsets with their measurement probabilities:
```python
[([7, 9], 0.3515625), ([7, 8, 1], 0.3271484375)]
```

## Key Quantum Techniques Used

### 1. Quantum Phase Estimation (QPE)
- **Purpose**: Encode arithmetic operations in quantum phases
- **Implementation**: Uses controlled phase gates and inverse QFT
- **Advantage**: Allows parallel computation of all subset sums

### 2. Inverse Quantum Fourier Transform (IQFT)
- **Purpose**: Convert frequency domain information back to computational basis
- **Implementation**: Series of Hadamard and controlled phase gates
- **Role**: Essential for bringing encoded sums into measurable form

### 3. Grover's Algorithm (Amplitude Amplification)
- **Purpose**: Amplify probability of measuring correct answers
- **Components**: Oracle + Diffuser operations
- **Iterations**: O(√N) where N = number of possible subsets
- **Speedup**: Quadratic improvement over classical brute force

### 4. Multi-Controlled Quantum Gates (MCX)
- **Purpose**: Implement complex conditional logic
- **Usage**: Oracle marking and diffuser operations
- **Function**: Flip target qubit only when all control qubits are |1⟩

## Practical Implementation Details

### Libraries and Dependencies
- **Qiskit**: Core quantum computing framework
- **Qiskit-Aer**: Quantum circuit simulator
- **NumPy**: Numerical computations for normalization and phase calculations

### Circuit Architecture
```
Sum Qubits:     |0⟩ ── H ── [QPE] ── [Oracle] ── [Diffuser] ── ... 
Index Qubits:   |0⟩ ── H ── [QPE] ── [Oracle] ── [Diffuser] ── ... ── M
Grover Ancilla: |1⟩ ── H ── ────── [Oracle] ── [Diffuser] ── ...
```

### Execution Options
1. **Simulation**: Local quantum simulator (default)
2. **Real Hardware**: IBM Quantum computers (requires account)

## Project Structure and Usage

### Files
- `qss/quantum_subset_sum.py`: Main algorithm implementation
- `qss/iqft.py`: Inverse quantum Fourier transform implementation  
- `qss/test_quantum_subset_sum.py`: Comprehensive unit tests
- `qss/execute.py`: Example usage script

### Example Usage
```python
from qss.quantum_subset_sum import QuantumSubsetSum

# Define problem
values = [5, 7, 8, 9, 1]
target_sum = 16

# Create and execute quantum algorithm
qss = QuantumSubsetSum(values, target_sum)
results = qss.execute(simulate=True)

# Display results
for subset, probability in results:
    print(f"Subset {subset} sums to {sum(subset)} with probability {probability:.4f}")
```

### Running Tests
```bash
python -m unittest qss.test_quantum_subset_sum
```

## Algorithm Complexity and Performance

### Classical vs Quantum
- **Classical Brute Force**: O(2ⁿ) - check all possible subsets
- **Quantum Algorithm**: O(√(2ⁿ)) iterations with O(n) operations per iteration
- **Quantum Advantage**: Quadratic speedup for large problem instances

### Limitations
- **NISQ Era**: Current quantum computers have limited qubits and high noise
- **Problem Size**: Practical for small to medium-sized problems (≤20 values)
- **Probabilistic**: Results are probabilistic, may need multiple runs

## Advanced Features

### Error Handling
- Graceful fallback when IBMQ (IBM Quantum) services unavailable
- Robust import handling for different Qiskit versions
- Comprehensive input validation

### Flexibility
- Supports positive and negative integers
- Handles multiple solutions automatically
- Configurable execution (simulation vs real hardware)
- Detailed measurement probability reporting

## References
- [Qiskit Documentation](https://qiskit.org/)
- [Quantum Phase Estimation Tutorial](https://qiskit.org/textbook/ch-algorithms/quantum-phase-estimation.html)
- [Grover's Algorithm](https://qiskit.org/textbook/ch-algorithms/grover.html)
- [Quantum Fourier Transform](https://qiskit.org/textbook/ch-algorithms/quantum-fourier-transform.html)

---
This project demonstrates a practical application of quantum computing to combinatorial optimization, showcasing how quantum algorithms can potentially solve NP-complete problems more efficiently than classical approaches.