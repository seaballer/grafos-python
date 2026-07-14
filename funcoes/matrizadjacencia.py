import numpy as np

def dimensaoMatriz(matriz):
    """
    Função que retorna a dimensão da matriz no formato (linhas, colunas) e a lista com os valores da sua diagonal.
    
    :param matriz: Matriz de adjacências

    :returns: Dimensão da matriz (linhas, colunas), lista com valores da diagonal.
    """
    diagonal = np.diagonal(matriz)
    print(np.shape(matriz), diagonal)

def valorCelula(matriz, i, j):
    """
    Função que imprime o elemento da posição [i][j] informado pelo usuário. Informa caso algum índice dado como entrada seja maior que
    a dimensão da matriz.
    
    :param array matriz: Matriz de adjacências
    :param int i: Posição i do elemento desejado na matriz
    :param int j: Posição j do elemento desejado na matriz

    :returns: Elemento da matriz na célula [i][j] ou mensagem de erro.
    """
    maxLinhas, maxColunas = np.shape(matriz)
    if i > maxLinhas or j > maxColunas:
        print("Erro")
        return
    print(f"Celula[{i}][{j}] = {matriz[i][j]}")
    
def criaDicionario(matriz):
    """
    Função que, a partir de uma matriz, constrói uma estrutura chave-valor do tipo dictionary em Python.

    Cada chave do dicionário corresponde ao índice da linha da matriz. O valor de cada chave corresponde a uma lista com os índices das colunas
    associadas à linha em questão, que possuam valor maior que 0.
    Caso o valor da coluna seja maior que 1, deve-se repetir o índice da coluna conforme o valor. Por exemplo, se a célula dada pela linha 1 e 
    coluna 2 tem valor 4, o valor 2 na lista da linha 1 precisará ser repetido 4 vezes.
    
    
    :param array matriz: Matriz de adjacências.

    :returns dict: Representação da matriz como lista de adjacências.
    """
    linhas, colunas = np.shape(matriz)
    keys = []
    values = [[] for _ in range(linhas)]
    listaAdj = {}
    # Análise de chaves
    for i in range(linhas):
        keys.append(i)
        for j in range(colunas):
            if matriz[i][j] > 0:
                values[i].append(j)
    for k, v in zip(keys, values):
        listaAdj[k] = v
    
    return listaAdj

def contaRegressivaFor(n):
    """
    Função que recebe um número n e imprime em cada linha um número correspondente à contagem regressiva de n até 1 utilizando o comando for.
    
    :param int n: Número inteiro.

    :returns: números inteiros.
    """
    for i in range(n, 0, -1):
        print(i)

def contaRegressivaWhile(n):
    """
    Função que recebe um número n e imprime em cada linha um número correspondente à contagem regressiva de n até 1 utilizando o comando while.
    
    :param int n: Número inteiro.

    :returns: números inteiros.
    """
    while n > 0:
        print(n)
        n -= 1

def contaRegressivaRecursao(n):
    """
    Função que recebe um número n e imprime em cada linha um número correspondente à contagem regressiva de n até 1 utilizando recursividade.
    
    :param int n: Número inteiro.

    :returns: números inteiros.
    """
    if n > 0:
        print(n)
        contaRegressivaRecursao(n-1)

def tipoGrafo(matriz):
    """
    Retorna o tipo do grafo representado por uma dada matriz de adjacências.

    :param array matriz: Matriz de adjacências.

    :returns int: 0 - simples;      1 - dígrafo;
                  20 - multigrafo;  21 - multigrafo dirigido;
                  30 - pseudografo; 31 - pseudografo dirigido
    """

    ordem = np.shape(matriz)[0]
    saida = 0

    # Direção
    for i in range(ordem):
        for j in range(ordem):
            if matriz[i][j] != matriz[j][i]:
                saida = 1
    
    # Pseudografo
    if np.sum(np.diagonal(matriz)) > 0:
        saida = 30 + saida
        return saida
    
    # Multigrafo
    for i in range(ordem):
        for j in range(i + 1, ordem):
            if matriz[i][j] > 1 or matriz[j][i] > 1:
                saida = 20 + saida
                return saida
    
    return saida

def verificaAdjacencia(matriz, vi, vj):
    return matriz[vi][vj] > 0 or matriz[vj][vi] > 0

def calcDensidade(matriz):
    ordem = np.shape(matriz)[0] # ordem também é a quantidade de vértices

    arestas = somaArestas(matriz)

    densidade = ( 2 * arestas ) / ( ordem * (ordem - 1) )
    
    return densidade

def somaArestas(matriz):

    ordem = np.shape(matriz)[0]
    arestas = 0

    # Grafo não dirigido
    if (tipoGrafo(matriz) % 2 == 0):
        for i in range(ordem):
            for j in range(i+1, ordem):
                if matriz[i][j] > 0:
                    arestas += matriz[i][j]
        arestas += np.sum(np.diagonal(matriz))
    # Grafo dirigido
    else:
        arestas += np.sum(matriz)

    return arestas

def insereAresta(matriz, vi, vj):
    matriz[vi][vj] += 1
    matriz[vj][vi] += 1
   
    return matriz 

def removeAresta(matriz, vi, vj):
    matriz[vi][vj] = 0
    matriz[vj][vi] = 0
    
    return matriz

def insereVertice(matriz):
    ordem = np.shape(matriz)[0]

    nova_matriz = np.array( [ [0 for _ in range(ordem+1)] for _ in range(ordem+1) ] )

    for i in range(ordem):
        for j in range(ordem):
            nova_matriz[i][j] = matriz[i][j]
    
    return nova_matriz

def removeVertice(matriz, vi):
    ordem = np.shape(matriz)[0]

    for i in range(ordem):
        matriz[vi][i] = -1
        matriz[i][vi] = -1
    
    return matriz

def grau(matriz, i):
    """
    Calcula o grau de um vértice em uma matriz de adjacências.
    
    """
    g = 0

    for m in matriz[i]:
        if m > 0:
            g+= 1

    return g

def caminhoEuleriano(matriz):
    """
    Verifica se um grafo possui um caminho Euleriano.

    :param array matriz: Matriz de adjacências.

    :returns bool: _True_ se grafo possui caminho Euleirano, _False_ caso contrário. 
    """

    # O caminho Euleriano é um caminho que visita toda aresta exatemente uma vez.
    
    ordem = np.shape(matriz)[0]

    t_impar = 0
    for i in range(ordem):
        g = grau(matriz, i)
        
        if g%2 == 1:
            t_impar += 1

    return (t_impar == 0 or t_impar == 2)
