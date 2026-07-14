"""
unionfind.py implementa as funções do algoritmo de UFDS.
Nesse repositório, ele é usado no algoritmo de Kruskal para verificação de ciclos.
"""

def init(n: int):
    link = [i for i in range(n)]
    size = [1 for _ in range(n)]

    return link, size

def find(link: list[int], x: int):
    if x != link[x]:
        link[x] = find(link, link[x])
    return link[x]

def union(link, size, a, b):
    a = find(link, a)
    b = find(link, b)

    if a == b:
        return False
    
    if (size[a] < size[b]):
        aux = a
        a = b
        b = aux
    
    size[a] += size[b]
    link[b] = a

    return True
