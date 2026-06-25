import pandas as pd
import os
from datetime import datetime

def salvar_em_excel(lista_dados):
    os.makedirs("dados/planilhas", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    caminho = f"dados/planilhas/alunos_{timestamp}.csv"

    df_novo = pd.DataFrame(lista_dados)
    df_novo.to_csv(caminho, index=False, sep=";")

    return caminho