import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    # Your code here
    max_value = np.max(scores)
    return scores - (max_value + np.log(np.sum(np.exp(scores - max_value))))