import numpy as np

def keyExpansion(key):
    matrix = np.frombuffer(key).reshape(4, 4).copy()
    print(matrix)