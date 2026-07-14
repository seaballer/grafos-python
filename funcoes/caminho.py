import numpy as np
import math
from sys import maxsize as MAX_INT
import matrizadjacencia as mat

def obtemCaminho(rota:list, vOrigem, vDestino):
    caminho = [vDestino]

    while vOrigem not in caminho:
        caminho.insert(0, rota[caminho[0]])
    
    return caminho

def dijkstra(matriz:np.ndarray, vOrigem:int, vDestino:int):
    """
    Obtém o caminho mínimo entre um vértice origem e um vértice destino a partir
    da matriz de adjacências de um grafo ponderado através do algoritmo de Dijkstra.

    :param np.ndarray matriz: Matriz de adjacências.
    :param int vOrigem: Vértice origem.
    :param int vDestino: Vértice destino.
    :returns list: Sequência de vértices correspondente ao caminho mínimo.
    :returns int: Custo do caminho.
    """

    ordem = np.shape(matriz)[0] # |V|
    custo = []       # Armazena o custo entre o vértice origem e os demais vértices do grafo
    rota = []        # Armazena o índice do vértice que precede o vértice v
    abertos = set()  # Conjunto de vértices abertos (todos os vértices começam abertos)
    fechados = set() # Conjunto de vértices fechados
    vizinhos = set() # Conjunto de vértices vizinhos ao vértice atual
    
    for i in range(ordem):
        custo.append(math.inf)
        rota.append(vOrigem)
        abertos.add(i)
    
    custo[vOrigem] = 0
    
    while abertos:
        menor = MAX_INT
        v = 0
        for a in abertos:   # Obtém o vértice aberto com menor custo
            if custo[a] < menor:
                menor = custo[a]
                v = a
        
        vizinhos.clear()
        for u in range(ordem):
            if mat.verificaAdjacencia(matriz, v, u):
                vizinhos.add(u)

        fechados.add(v)
        abertos.remove(v)
        vizinhos -= fechados

        for u in vizinhos:  # Verifica se é menos custoso passar pelos vizinhos
            if custo[u] > custo[v] + matriz[v][u]:
                custo[u] = custo[v] + matriz[v][u]  # Atualiza custo do vértice
                rota[u] = v # Atualiza antecedente do vértice
        
    caminho = obtemCaminho(rota, vOrigem, vDestino)
    
    return caminho, custo[vDestino]