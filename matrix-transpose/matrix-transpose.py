import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    # Write code here
    # Acopy = np.ascontiguousarray(A)
    I = len(A)
    J = len(A[0])
    Acopy = np.zeros((J,I))

    for i in range(J):
        for j in range(I):
            Acopy[i][j] = A[j][i] 

    return Acopy
    
    pass
