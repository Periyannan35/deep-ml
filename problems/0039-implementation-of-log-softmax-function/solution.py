import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    # Your code here
    zi=np.max(scores)
    res= zi+np.log(np.sum(np.exp(scores-zi)))
    return scores-res