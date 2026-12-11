"""O Organizador: coordena o trabalho.
Pergunta para a estratégia, move o arquivo e avisa os observadores.
"""
import shutil


class Organizador:
    def __init__(self, estrategia):
        self.estrategia = estrategia
        self.observadores = []

    def inscrever(self, observador):
        self.observadores.append(observador)

    def organizar(self, pasta):
        for arquivo in sorted(pasta.iterdir()):
            if not arquivo.is_file():
                continue

            nome_da_pasta = self.estrategia.escolher_pasta(arquivo)
            destino = pasta / nome_da_pasta
            destino.mkdir(exist_ok=True)
            shutil.move(str(arquivo), str(destino / arquivo.name))

            for observador in self.observadores:
                observador.avisar(arquivo, nome_da_pasta)
