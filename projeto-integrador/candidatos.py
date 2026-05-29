class Candidato:
    def __init__(self, numero, nome, partido):
        self.numero = numero
        self.nome = nome
        self.partido = partido
        self.__votos = 0

    @property
    def votos(self):
        return self.__votos

    def registrar_voto(self):
        self.__votos += 1

    def __str__(self):
        return f"[{self.numero}] {self.nome} ({self.partido})"


class Eleitor:
    def __init__(self, id_eleitor, nome):
        self.id_eleitor = id_eleitor
        self.nome = nome
        self.__ja_votou = False

    @property
    def ja_votou(self):
        return self.__ja_votou

    def registrar_participacao(self):
        self.__ja_votou = True