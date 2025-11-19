from .competencia import Competencia

class Perfil:
    def __init__(self, nome: str):
        self.nome = nome
        self.competencias = []

    def adicionar_competencia(self, nome, nivel):
        comp = Competencia(nome, nivel)
        self.competencias.append(comp)

    def listar_competencias(self):
        for c in self.competencias:
            print(f"- {c.nome}: {c.nivel}")
