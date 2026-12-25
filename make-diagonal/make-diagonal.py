import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    diag=[]
    for i in range(len(v)):
        row=np.zeros(len(v),dtype=np.array(v).dtype)
        row[i]=v[i]
        diag.append(row)
    return np.array(diag)