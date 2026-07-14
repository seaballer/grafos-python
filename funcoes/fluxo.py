import numpy as np

def fordfulkerson(matriz: np.ndarray, s, t):
    """
    Implementa o algoritmo de Ford-Fulkerson para cálculo do fluxo máximo em uma rede de fluxos.
    
    :param matriz: Matriz de adjacências.
    :type matriz: np.ndarray
    :param s: Vértice fonte.
    :param t: Vértice sorvedouro.
    """
    matResidual = matriz
    fluxo = 0
    
