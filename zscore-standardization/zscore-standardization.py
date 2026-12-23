import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    xmean=np.mean(X,axis=axis,keepdims=True)
    xstd=np.std(X,axis=axis,keepdims=True)
    result=np.zeros_like(X,dtype=float)

    np.divide(X-xmean, xstd, out=result, where=xstd>eps)

    return result