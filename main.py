import os
from leitor_pdf import extrair_dados_pdf
from exportador_excel import salvar_em_excel

def processar_pdfs():

    pasta = "dados/pdfs"
    os.makedirs(pasta, exist_ok=True)

    arquivos = os.listdir(pasta)

    lista_dados = []
    i = 0

    while i < len(arquivos):

        arquivo = arquivos[i]

        if arquivo.endswith(".pdf"):
            caminho_pdf = os.path.join(pasta, arquivo)
            dados = extrair_dados_pdf(caminho_pdf)
            lista_dados.append(dados)

        i += 1

    if lista_dados:
        salvar_em_excel(lista_dados)

    print("Processamento finalizado!")

if __name__ == "__main__":
    processar_pdfs()