import numpy as np

def ordenacaoTopologica(listaAdj:dict):
    """
    Obtém a ordenação topológica de um grafo acíclico direcionado utilizando busca em profundidade.

    :param dict listaAdj: Lista de adjacências.

    :returns list: Lista com os índices dos vértices conforme ordem topológica.
    """
    sequencia = []
    visitado = [0 for _ in range(len(listaAdj))]

    def dfs(v):
        visitado[v] = 1
        
        for u in listaAdj[v]:
            if visitado[u] == 0:
                if dfs(u) == False:
                    return False
            elif visitado[u] == 1:
                return False
        
        visitado[v] = 2
        sequencia.insert(0, v)

        return True

    for v in listaAdj:
        if visitado[v] == 0:
            if dfs(v) == False:
                return "NÃO DAG"

    return sequencia

def kahn(listaAdj:dict):
    """
    Obtém a ordenação topológica de um grafo acíclico direcionado utilizando o algoritmo de Kahn.

    :param dict listaAdj: Lista de adjacências.

    :returns list: Lista com os índices dos vértices conforme ordem topológica.
    """
    sequencia = []
    fontes = []
    ocorrencias = [0 for _ in range(len(listaAdj))]
    
    for v in listaAdj:
        for w in listaAdj[v]:
            ocorrencias[w] += 1
    
    for v in range(len(listaAdj)):
        if ocorrencias[v] == 0:
            fontes.append(v)

    while fontes:
        v = fontes.pop(0)
        sequencia.append(v)

        for u in listaAdj[v]:
            ocorrencias[u] -= 1
            if ocorrencias[u] == 0:
                fontes.append(u)
    
    if sum(ocorrencias) == 0:
        return sequencia
    else:
        return "NÃO DAG"

def temposVertices(listaAdj:dict, v:int):
    """
    Obtém  o  tempo  de  descoberta  (TD)  e  o  tempo  de  término  (TT)  da  análise  dos 
    adjacentes de cada vértice do grafo  a partir de um  dado vértice  v  conforme a busca 
    em profundidade.

    :param dict listaAdj: Lista de adjacências.
    :param int v: Vértice de início.

    :returns dict: Sequência de vértices no formato {idVertice: TD/TT}
    """
    n = len(listaAdj)
    visitado = [0 for _ in range(n)]
    descoberta = [0 for _ in range(n)]
    termino = [0 for _ in range(n)]
    tempo = 0
    sequencia = {}

    def dfs(v):
        nonlocal tempo
        
        visitado[v] = 1
        
        tempo += 1
        descoberta[v] = tempo
        
        for u in listaAdj[v]:
            if visitado[u] == 0:
                dfs(u)
        
        tempo += 1
        termino[v] = tempo

        return None

    dfs(v)

    for v in listaAdj:
        if visitado[v] == 0:
            dfs(v)
    
    for v in listaAdj:
        sequencia[v] = f"{descoberta[v]}/{termino[v]}"
    
    return sequencia

def classificacaoArestas(listaAdj:dict, v:int):
    """
    Obtém o tipo das arestas que ligam os vértices de um grafo via busca em profundidade.

    :param dict listaAdj: Lista de adjacências.
    :param int v: Vértice de início.

    :returns np.ndarray: Matriz de adjacências descrevendo o tipo de cada aresta do grafo:\n
        * 'T': Tree;\n
        * 'B': Back;\n
        * 'F': Forward;\n
        * 'C': Cross.\n
    """
    n = len(listaAdj)
    cor = ["branco" for _ in range(n)]
    tipoAresta = [[' ' for _ in range(n)] for _ in range(n)]
    descoberta = [0 for _ in range(n)]
    termino = [0 for _ in range(n)]
    tempo = 0

    def dfs(v):
        nonlocal tempo
        
        cor[v] = "cinza"
        
        tempo += 1
        descoberta[v] = tempo
        
        for u in listaAdj[v]:
            if cor[u] == "branco":
                tipoAresta[v][u] = 'T'
                dfs(u)
            elif cor[u] == "cinza":
                tipoAresta[v][u] = 'B'
            else:    # cor[u] == "preto"
                if descoberta[v] < descoberta[u]:
                    tipoAresta[v][u] = 'F'
                else:
                    tipoAresta[v][u] = 'C'
        
        cor[v] = "preto"

        tempo += 1
        termino[v] = tempo

        return None

    for v in listaAdj:
        if cor[v] == "branco":
            dfs(v)
    
    return np.array(tipoAresta)
