from models.carreira import Carreira
from data.carreiras_padrao import carreiras as dados

class Recomendador:
    def __init__(self):
        self.carreiras = [
            Carreira(c["nome"], c["competencias"])
            for c in dados
        ]

    def recomendar(self, perfil):
        resultados = []

        for carreira in self.carreiras:
            score = 0

            for comp in carreira.competencias_requeridas:
                for user_comp in perfil.competencias:
                    if user_comp.nome == comp:
                        score += min(user_comp.nivel, carreira.competencias_requeridas[comp])

            resultados.append((carreira.nome, score))

        resultados.sort(key=lambda x: x[1], reverse=True)
        return resultados[:3]
