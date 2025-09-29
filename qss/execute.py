import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from quantum_subset_sum import QuantumSubsetSum

q = QuantumSubsetSum([5, 7, 8, 9, 1], 16)
result = q.execute()
print("Found subsets:", result)