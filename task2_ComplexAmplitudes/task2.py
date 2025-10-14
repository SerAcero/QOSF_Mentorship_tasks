import numpy as np

def get_input_amplitudes(n_qubits):
    """Generates a random complex amplitude vector for n_qubits qubits.

    Args:
        n_qubits (int): Number of qubits.

    Returns:
        np.ndarray: A complex amplitude vector of shape (2**n_qubits,) with not normalized amplitudes.
    """
    # Random complex numbers in the unit circle
    amplitudes = np.sqrt(np.random.uniform(0, 1, 2**n_qubits)) * np.exp(1.j * np.random.uniform(0, 2 * np.pi, 2**n_qubits))

    return amplitudes

def normalize_amplitudes(amplitudes):
    """Normalizes a complex amplitude vector.
    Args:
        amplitudes (np.ndarray): A complex amplitude vector.

    Returns:
        np.ndarray: A complex amplitude vector of shape (2**n_qubits,) with normalized amplitudes.
    """
    amplitudes /= np.linalg.norm(amplitudes)
    return amplitudes


if __name__ == "__main__":
    n_qubits = 2
    amplitudes = get_input_amplitudes(n_qubits)
    print("Random complex amplitudes for", n_qubits, "qubits:")
    print(amplitudes)
    print("Norm of the amplitude vector:", np.linalg.norm(amplitudes))
    normalized_amplitudes = normalize_amplitudes(amplitudes)
    print("Normalized complex amplitudes:")
    print(normalized_amplitudes)
    print("Norm of the amplitude vector:", np.linalg.norm(normalized_amplitudes))