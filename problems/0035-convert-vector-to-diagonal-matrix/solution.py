import numpy as np

def make_diagonal(x):
    # Your code here
    v=len(x)
    a=np.zeros((v,v))
    for i in range(v):
        a[i][i] = x[i]
    return a
    pass