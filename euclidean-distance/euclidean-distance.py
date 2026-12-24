import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    d=0
    for i in range(len(x)):
        d+=(x[i]-y[i])**2
    dist=np.sqrt(d)
    return dist
    