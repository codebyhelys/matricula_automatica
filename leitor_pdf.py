import unicodedata
from pypdf import PdfReader
import re

contador_codigo = 1

def remover_acentos(texto):
    if not texto:
        return ""

    texto = unicodedata.normalize("NFKD", texto)
    texto = texto.encode("ASCII", "ignore").decode("ASCII")

    # remove qualquer caractere especial
    texto = re.sub(r"[^A-Za-z0-9\s,.\-/@]", "", texto)

    return texto.strip()


def extrair_dados_pdf(caminho_pdf):

    global contador_codigo

    campos = [
        "Codigo","Nome","CPF","RG","DataNascimento",
        "Endereco","Complemento","Bairro","Cidade",
        "Estado","CEP","Telefones","Email",
        "Naturalidade","NaturalidadeUF","Nacionalidade",
        "Curso","Turno","Unidade","Responsavel"
    ]

    mapa_pdf = {
        "Endereco": "Endereço",
        "DataNascimento": "Data Nascimento"
    }

    dados = {campo: "" for campo in campos}

    dados["Codigo"] = contador_codigo
    contador_codigo += 1

    reader = PdfReader(caminho_pdf)

    texto = ""
    for page in reader.pages:
        texto += page.extract_text() or ""


    for campo in campos:

        nome_pdf = mapa_pdf.get(campo, campo)

        padrao = rf"{nome_pdf}\s*:+\s*(.*)"

        resultado = re.search(padrao, texto)

        if resultado:
            dados[campo] = resultado.group(1).strip()

    # RG igual CPF
    dados["RG"] = dados["CPF"]

    # CEP
    cep = re.search(r"\b\d{5}-\d{3}\b", texto)
    if cep:
        dados["CEP"] = cep.group()

    # Cidade / Estado
    cidade_estado = re.search(
        r"Cidade/Estado\s*::\s*([A-Za-zÀ-ÿ\s]+)\s*/\s*([A-Z]{2})", texto
    )

    if cidade_estado:
        dados["Cidade"] = cidade_estado.group(1).strip()
        dados["Estado"] = cidade_estado.group(2).strip()

    # Data nascimento
    data_nascimento = re.search(r"\b\d{2}/\d{2}/\d{4}\b", texto)

    if data_nascimento:
        dados["DataNascimento"] = data_nascimento.group()


    # CPF somente números
    if dados["CPF"]:
        cpf = re.sub(r"\D", "", dados["CPF"])
        dados["CPF"] = "'" + cpf.zfill(11)

    # RG somente números
    if dados["RG"]:
        rg = re.sub(r"\D", "", dados["RG"])
        dados["RG"] = "'" + rg.zfill(11)

    # telefone
    if dados["Telefones"]:
        dados["Telefones"] = re.sub(r"[^0-9()\- ]", "", dados["Telefones"])

    # email
    if dados["Email"]:
        dados["Email"] = dados["Email"].replace(" ", "")
        dados["Email"] = dados["Email"].replace(".com.", ".com")

    # endereço
    if dados["Endereco"]:
        dados["Endereco"] = re.sub(r"\(.*?\)", "", dados["Endereco"])
        dados["Endereco"] = dados["Endereco"].replace("Rua ::", "")
        dados["Endereco"] = dados["Endereco"].strip()

    # obrigatórios
    dados["Naturalidade"] = dados["Cidade"]
    dados["NaturalidadeUF"] = dados["Estado"]
    dados["Nacionalidade"] = "Brasileiro"
    dados["Responsavel"] = "Aluno"

    for chave in dados:
        if isinstance(dados[chave], str):
            dados[chave] = remover_acentos(dados[chave])

    return dados