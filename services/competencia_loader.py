from data.carreiras_padrao import carreiras

def carregar_competencias_unicas():
    lista = set()

    for carreira in carreiras:
        for comp in carreira["competencias"].keys():
            lista.add(comp)

    return sorted(lista)
