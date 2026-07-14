def bfs(listaAdj:dict, v):
    """
    Obtém a ordem de visita dos vértices a partir de uma lista de adjacências
    através do algoritmo de busca em largura.

    :param dict listaAdj: Lista de adjacências do grafo.
    :param v: Vértice inicial da busca.

    :returns list: Lista com a ordem de visita dos vértices.
    """
    Q = []
    S = []
    Q.append(v)

    while (len(Q) > 0):
        v = Q.pop(0)
        for adj in listaAdj[v]:
            if adj not in Q and adj not in S:
                Q.append(adj)
        S.append(v)

    for v in listaAdj:
        if v not in S:
            S.append(v)
            for adj in listaAdj[v]:
                if adj not in Q and adj not in S:
                    S.append(adj)

    return S

def _dfs_recursivo(listaAdj:dict, v, V:list):
    """
    Realiza a visita recursiva de um componente do grafo.

    :param dict listaAdj: Lista de adjacências do grafo.
    :param v: Vértice atual.
    :param list V: Lista com os vértices visitados.
    """
    V.append(v)
    for adj in listaAdj[v]:
        if adj not in V:
            _dfs_recursivo(listaAdj, adj, V)

def dfs_recursivo(listaAdj:dict, v):
    """
    Obtém a ordem de visita dos vértices a partir de uma lista de adjacências
    através do algoritmo de busca em profundidade recursivo.

    :param dict listaAdj: Lista de adjacências do grafo.
    :param v: Vértice inicial da busca.

    :returns list: Lista com a ordem de visita dos vértices.
    """
    V = []
    _dfs_recursivo(listaAdj, v, V)

    for v in listaAdj:
        if v not in V:
            _dfs_recursivo(listaAdj, v, V)

    return V

def dfs_iterativo(listaAdj:dict, v):
    """
    Obtém a ordem de visita dos vértices a partir de uma lista de adjacências
    através do algoritmo de busca em profundidade iterativo.

    :param dict listaAdj: Lista de adjacências do grafo.
    :param v: Vértice inicial da busca.

    :returns list: Lista com a ordem de visita dos vértices.
    """
    id = [n for n in listaAdj]
    V = []
    S = [v]

    while id:
        while S:
            v = S[-1]
            if v not in V:
                V.append(v)
            adj = [n for n in listaAdj[v] if n not in V] #listaAdj[v] - V
            if adj:
                S.append(adj[0])
            else:
                S.pop(-1)

        id = [i for i in id if i not in V] #id - V
        if id:
            S.append(id[0])

    return V