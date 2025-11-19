class Competencia:
    def __init__(self, nome: str, nivel: int):
        self.nome = nome
        self.nivel = nivel  # valor entre 0 e 10

    def __repr__(self):
        return f"{self.nome}: {self.nivel}"
