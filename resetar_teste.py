"""Recria a pasta_teste com arquivos soltos, para repetir a demonstração.
Uso: python resetar_teste.py
"""
import os
import shutil
import time
from pathlib import Path

pasta = Path(__file__).parent / "pasta_teste"

if pasta.exists():
    shutil.rmtree(pasta)
pasta.mkdir()

# (nome do arquivo, quantos dias atrás foi modificado)
arquivos = [
    ("foto_ferias.png", 2),
    ("selfie.jpg", 40),
    ("relatorio_final.pdf", 5),
    ("trabalho_faculdade.docx", 70),
    ("anotacoes.txt", 1),
    ("gastos_do_mes.xlsx", 35),
    ("musica_favorita.mp3", 100),
    ("video_aula.mp4", 10),
    ("programa.exe", 3),
]

agora = time.time()
for nome, dias_atras in arquivos:
    caminho = pasta / nome
    caminho.write_text("arquivo de exemplo")
    data = agora - dias_atras * 24 * 3600
    os.utime(caminho, (data, data))

print(f"pasta_teste recriada com {len(arquivos)} arquivos.")
