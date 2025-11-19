class Carreira:
    def __init__(self, nome, competencias_requeridas):
        self.nome = nome
        self.competencias_requeridas = competencias_requeridas

    def __repr__(self):
        return self.nome
