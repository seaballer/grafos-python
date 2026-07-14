import numpy as np

def criaListaAdjacencias(matriz:np.ndarray):
    """
    Função que, a partir de uma matriz, constrói uma estrutura chave-valor do tipo dictionary em Python.

    Cada chave do dicionário corresponde ao índice da linha da matriz. O valor de cada chave corresponde a uma lista com os índices das colunas
    associadas à linha em questão, que possuam valor maior que 0.
    Caso o valor da coluna seja maior que 1, deve-se repetir o índice da coluna conforme o valor. Por exemplo, se a célula dada pela linha 1 e 
    coluna 2 tem valor 4, o valor 2 na lista da linha 1 precisará ser repetido 4 vezes.
    
    
    :param np.ndarray matriz: Matriz de adjacências.

    :returns: Representação da matriz como dicionário.
    """
    linhas, colunas = np.shape(matriz)
    keys = []
    values = [[] for _ in range(linhas)]
    matrizDict = {}
    # Análise de chaves
    for i in range(linhas):
        keys.append(i)
        for j in range(colunas):
            if matriz[i][j] > 0:
                for k in range(matriz[i][j]):
                    values[i].append(j)
    for k, v in zip(keys, values):
        matrizDict[k] = v
    
    return matrizDict

def contaOcorrencias(listaAdj:dict, k:int, valor:int):
    """
    Conta a ocorrência de um valor em uma chave.

    :param dict listaAdj: Lista de adjacências.
    :param int k: Chave da lista de adjacências a ser analisada.
    :param int valor: Valor a ser buscado na lista de adjacências.
    
    :returns int: Quantidade de ocorrências de valor em listaAdj[k].
    """

    return listaAdj[k].count(valor)

def tipoGrafo(listaAdj:dict):
    """
    Retorna o tipo do grafo representado por uma dada lista de adjacências.

    :param dict listaAdj: Lista de adjacências.

    :returns int: 0 - simples;      1 - dígrafo;
                  20 - multigrafo;  21 - multigrafo dirigido;
                  30 - pseudografo; 31 - pseudografo dirigido
    """

    saida = 0
    dirigido = False
    multigrafo = False
    pseudografo = False

    for k in listaAdj.keys():
        for v in listaAdj[k]:
            if k not in listaAdj[v]:
                dirigido = True
            
            if k == v:
                pseudografo = True

            if contaOcorrencias(listaAdj, k, v) > 1:
                multigrafo = True
            
    if pseudografo:
        saida = 31 if dirigido else 30
    elif multigrafo:
        saida = 21 if dirigido else 20
    else:
        saida = 1 if dirigido else 0
    
    return saida

def somaArestas(listaAdj:dict):
    """
    Retorna a quantidade de arestas em uma lista de adjacências.

    :param dict listaAdj: Lista de adjacências.

    :returns int: Quantidade de arestas na lista de adjacências.
    """
    
    soma = 0
    lacos = 0

    for k, l in listaAdj.items():
        soma += len(l)
        lacos += l.count(k)

    # Não dirigido
    if (tipoGrafo(listaAdj) % 2 == 0):
        soma = ((soma - lacos) // 2) + lacos

    return soma
    
def calcDensidade(listaAdj:dict):
    """
    Retorna o valor da densidade do grafo.

    :param dict listaAdj: Lista de adjacências.

    :returns float: Valor da densidade com precisão de 3 casas decimais.
    """

    vertices = len(listaAdj)
    arestas = somaArestas(listaAdj)

    if (tipoGrafo(listaAdj) % 2 == 0):
        densidade = ( 2 * arestas ) / ( vertices * (vertices - 1) )
    else:
        densidade = ( arestas ) / ( vertices * (vertices - 1) )
    
    return round(densidade, 3)

def insereAresta(listaAdj:dict, vi:int, vj:int):
    """
    Insere uma aresta no grafo considerando o par de vértices Vi e Vj.

    :param dict listaAdj: Lista de adjacências.
    :param int vi: Indica o índice do vértice Vi.
    :param int vj: Indica o índice do vértice Vj.

    :returns dict: Lista de adjacências com a aresta inserida.
    """

    # Não dirigido
    if (tipoGrafo(listaAdj) % 2 == 0):
        listaAdj[vj].append(vi)
        listaAdj[vj].sort()
    
    listaAdj[vi].append(vj)
    listaAdj[vi].sort()

    return listaAdj

def insereVertice(listaAdj):
    """
    Insere um vértice no grafo.

    :param dict listaAdj: Lista de adjacências.

    :returns dict: Lista de adjacências com o vértice inserido.
    """
    vi = len(listaAdj)
    listaAdj[vi] = []

    return listaAdj

def removeAresta(listaAdj, vi, vj):
    """
    Remove uma aresta no grafo considerando o par de vértices Vi e Vj.

    :param dict listaAdj: Lista de adjacências.
    :param int vi: Indica o índice do vértice Vi.
    :param int vj: Indica o índice do vértice Vj.

    :returns dict: Lista de adjacências com a aresta removida.
    """

    # Não dirigido
    if (tipoGrafo(listaAdj) % 2 == 0):
        listaAdj[vj].remove(vi)
    listaAdj[vi].remove(vj)

    return listaAdj

def removeVertice(listaAdj, vi):
    """
    Remove um vértice no grafo.

    :param dict listaAdj: Lista de adjacências.
    :param int vi: Indica o índice do vértice Vi a ser removido.

    :returns dict: Lista de adjacências com o vértice removido.
    """

    for l in listaAdj.values():
        while vi in l:
            l.remove(vi)
    
    del listaAdj[vi]

    return listaAdj

def verificaAdjacencia(listaAdj, vi, vj):
    """
    Verifica se os vértices Vi e Vj são adjacentes em um grafo representado por uma lista de adjacências.

    :param dict listaAdj: Lista de adjacências.
    :param int vi: Indica o índice do vértice Vi.
    :param int vj: Indica o índice do vértice Vj.

    :returns bool: `True` se os vértices são adjacentes, `False` caso contrário.
    """

    return vj in listaAdj[vi]
