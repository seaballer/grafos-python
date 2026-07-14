def BFS(listaAdj:dict, v):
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

def recursaoDFS(listaAdj:dict, v, V:list):
    V.append(v)
    for adj in listaAdj[v]:
        if adj not in V:
            recursaoDFS(listaAdj, adj, V)

def DFSRec(listaAdj:dict, v):
    V = []
    recursaoDFS(listaAdj, v, V)

    for v in listaAdj:
        if v not in V:
            recursaoDFS(listaAdj, v, V)
    
    print(V)

def DFSIt(listaAdj:dict, v):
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
    
    print(V)

if __name__ == "__main__":
    #BFS({0: [2, 4], 1: [2, 4], 2: [0, 1, 4], 3: [], 4: [0, 1, 2, 5, 6], 5: [4, 6], 6: [4, 5]}, 0)
    DFSRec({0: [1, 2, 6], 1: [0, 3, 4], 2: [0, 6, 7], 3: [1, 4, 5], 4: [1, 3, 5], 5: [3, 4], 6: [0, 2, 7], 7: [2, 6]}, 0)