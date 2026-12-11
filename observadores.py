"""PADRÃO OBSERVER
Cada classe reage quando o Organizador avisa que moveu um arquivo.
Todas têm o mesmo método: avisar.
"""
from datetime import datetime


class MostrarNaTela:
    def avisar(self, arquivo, pasta):
        print(f"  {arquivo.name}  ->  {pasta}/")


class SalvarNoLog:
    def __init__(self, caminho_log):
        self.caminho_log = caminho_log

    def avisar(self, arquivo, pasta):
        agora = datetime.now().strftime("%d/%m/%Y %H:%M")
        with open(self.caminho_log, "a", encoding="utf-8") as log:
            log.write(f"{agora} - {arquivo.name} movido para {pasta}\n")
