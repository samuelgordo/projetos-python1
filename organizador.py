import tkinter
import os
from tkinter.filedialog import askdirectory
caminho = askdirectory(title="selecione uma pasta")
lista_de_arquivos = os.listdir(caminho)
print(lista_de_arquivos)
locais = {
    "Imagens":[".jpeg", ".png"],
    "Videos":[".mp4"],
    "Planilhas":[".xlsx"],
    "pdfs":[".pdf"]
}
for arquivo in lista_de_arquivos:
    nome, extensao =os.path.splitext(f"{caminho}/{arquivo}")
    for pastas in locais:
        if extensao in locais[pastas]:
            if not os.path.exists(f"{caminho}/{pastas}"):
                os.mkdir(f"{caminho}/{pastas}")
            os.rename(f"{caminho}/{arquivo}", f"{caminho}/{pastas}/{arquivo}")