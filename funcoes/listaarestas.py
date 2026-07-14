import numpy as np

def geraListaArestas(matriz: np.ndarray):
    """
    Gera uma lista de arestas baseada em uma matriz de adjacências.\n
    A lista de arestas é ordenada por peso.

    :param np.ndarray matriz: Matriz de adjacências.

    :returns arcs - list[(int, int, int)]: Lista de arestas contendo primeiro elemento, segundo elemento, e peso equivalente à distância entre os dois.
    """

    arcs = []
    ordem = np.shape(matriz)[0]

    for i in range(ordem):
        for j in range(ordem):

            if matriz[i][j] > 0:
                arcs.append( (i, j, matriz[i][j]) )

    return arcs