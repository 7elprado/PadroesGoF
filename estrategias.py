"""PADRÃO STRATEGY
Cada classe é uma regra diferente para escolher a pasta de destino.
Todas têm o mesmo método: escolher_pasta.
"""
from datetime import datetime


class PorTipo:
    TIPOS = {
        "Imagens": [".jpg", ".jpeg", ".png", ".gif"],
        "Documentos": [".pdf", ".doc", ".docx", ".txt"],
        "Planilhas": [".xls", ".xlsx", ".csv"],
        "Videos": [".mp4", ".mkv", ".mov"],
        "Musicas": [".mp3", ".wav"],
    }

    def escolher_pasta(self, arquivo):
        for pasta, extensoes in self.TIPOS.items():
            if arquivo.suffix.lower() in extensoes:
                return pasta
        return "Outros"


class PorMes:
    def escolher_pasta(self, arquivo):
        data = datetime.fromtimestamp(arquivo.stat().st_mtime)
        return data.strftime("%Y-%m")
