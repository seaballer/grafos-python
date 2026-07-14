from listaarestas import geraListaArestas
import unionfind as uf
import numpy as np
import math

def prim(matriz:np.ndarray):
    """
    Obtém as arestas da árvore geradora mínima partir da matriz de adjacências de um grafo 
    ponderado através do algoritmo de Prim.

    :param np.ndarray matriz: Matriz de adjacências.

    :returns tuple<list, int>: Sequência de arestas correspondente a árvore geradora mínima e inteiro 
        representando o custo da árvore geradora mínima.
    """
    ordem = np.shape(matriz)[0]

    custo = 0
    s = [0]
    n = [x for x in range(1, ordem)]
    tree = []

    while len(tree) < ordem-1:
        menorCusto = math.inf

        for v in s:
            for u in n:
                if (matriz[v][u] > 0 and matriz[v][u] < menorCusto):
                    menorCusto = matriz[v][u]
                    menorV = v
                    menorU = u
        
        s.append(menorU)
        n.remove(menorU)
        tree.append((menorV, menorU))
        custo += menorCusto

    return (tree, custo)

def kruskal(matriz: np.ndarray):
    """
    Obtém as arestas da árvore geradora mínima partir da matriz de adjacências de um grafo 
    ponderado através do algoritmo de Kruskal.

    :param np.ndarray matriz: Matriz de adjacências.

    :returns tuple<list, int>: Sequência de arestas correspondente a árvore geradora mínima e inteiro 
        representando o custo da árvore geradora mínima.
    """

    ordem = np.shape(matriz)[0]
    arcs = geraListaArestas(matriz)
    custo = 0
    tree = []

    link, size = uf.init(ordem)
    for u, v, w in arcs:
        if uf.union(link, size, u, v):
            tree.append((u, v))
            custo += w
    
    return tree
