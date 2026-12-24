import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    a=np.array(a)
    b=np.array(b)
    DP=np.dot(a,b)
    Ma=np.sum(a**2)
    Ma=np.sqrt(Ma)
    Mb=np.sum(b**2)
    Mb=np.sqrt(Mb)
    if(Ma==0 or Mb==0):
        return 0
    else:
        return DP/(Ma*Mb)