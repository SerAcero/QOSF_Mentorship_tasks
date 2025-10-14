import unittest
import numpy as np  

from task2 import get_input_amplitudes, normalize_amplitudes    

class TestComplexAmplitudes(unittest.TestCase):

    def test_is_normalized(self):
        n_qubits = 2
        amplitudes = get_input_amplitudes(n_qubits)
        amplitudes = normalize_amplitudes(amplitudes)
        norm = np.linalg.norm(amplitudes)
        self.assertAlmostEqual(norm, 1.0, places=6)

    def test_correct_dimensions(self):
        n_qubits = 2
        amplitudes = get_input_amplitudes(n_qubits)
        self.assertEqual(amplitudes.shape, (2**n_qubits,))


if __name__ == "__main__":
    unittest.main()