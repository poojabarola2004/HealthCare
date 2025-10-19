import numpy as np

def generate_embedding(text: str, size: int = 384):
    # Dummy embedding for testing (replace with real model)
    np.random.seed(abs(hash(text)) % (10 ** 8))
    return np.random.rand(size).tolist()
