import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    x = np.asarray(X, dtype=float)

    xmin = np.min(X, axis=axis, keepdims=True)
    xmax = np.max(X, axis=axis, keepdims=True)
    range_ = xmax - xmin

    result = np.zeros_like(X, dtype=float)
    np.divide(X - xmin, range_, out=result, where=range_ > eps)

    return result