import numpy as np
import json
import os

def leiturajson(nomeInstancia:str, path:str="./"):
    """
    Obtém uma matriz de adjacências a partir de um arquivo fonte .json.

    :param str nomeInstancia: Nome da instância.
    :param str path: Caminho de saída.
    :returns np.ndarray/dict: Representação do grafo.
    """
    instancia = os.path.join(path, nomeInstancia)
    
    with open(instancia, 'r') as arquivo:
        conteudo = json.load(arquivo)

    if isinstance(conteudo, dict) and "tipo" in conteudo:
        tipo = conteudo["tipo"]
        dado = conteudo["dado"]

        if tipo == "matriz":
            return np.array(dado)
        elif tipo == "lista":
            return {int(k): v for k, v in dado.items()}
        else:
            raise ValueError("Formato de grafo não reconhecido.")

def escritajson(grafo:any, nomeInstancia:str, path:str="./"):
    """
    Escreve uma representação de um grafo em um arquivo .json.
    
    :param np.ndarray/dict grafo: Representação de um grafo.\n
        O grafo deve estar em uma de 3 representações possíveis:\n
            * Matriz de adjacências (formato *np.ndarray*);\n
            * Matriz de incidências (formato *np.ndarray*);\n
            * Lista de adjacências (formato *dict*).
    :param str nomeInstancia: Nome a ser salvo no arquivo.
    :param str path: Caminho de saída.
    """
    instancia = os.path.join(path, f"{nomeInstancia}.json")

    if isinstance(grafo, np.ndarray):
        tipo = "matriz"
        dado = grafo.tolist()
    elif isinstance(grafo, dict):
        tipo = "lista"
        dado = grafo
    else:
        raise TypeError("Formato de grafo não reconhecido.")
    
    conteudo = {
        "tipo": tipo,
        "dado": dado
    }
    
    with open(instancia, 'w') as arquivo:
        json.dump(conteudo, arquivo, ensure_ascii=False, indent=4)
    
    print(f"Escrita realizada com sucesso: {instancia}")

    return None

    

