import numpy as np

def matrix_trace(A: list) -> float:
    sum=0.0
    for i in range(len(A)):
            sum+=A[i][i]
    return sum