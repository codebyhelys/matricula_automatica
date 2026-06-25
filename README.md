# matricula_automatica

Projeto simples para extrair dados de PDF de matrículas e exportar para planilhas (CSV/Excel). Inclui uma interface mínima em [interface.py](interface.py) e scripts de processamento em [leitor_pdf.py](leitor_pdf.py), [exportador_excel.py](exportador_excel.py) e [main.py](main.py).

## Recursos
- Extrai informações de PDFs de matrícula
- Exporta resultados para planilhas em `dados/planilhas/`
- Interface gráfica opcional via `interface.py`

## Requisitos
- Python 3.8+
- Dependências listadas em [requirements.txt](requirements.txt)

## Instalação (Windows)
1. Criar e ativar ambiente virtual:

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Instalar dependências:

```bash
pip install -r requirements.txt
```

## Uso
- Coloque os PDFs na pasta `dados/pdfs/`.
- Para rodar em linha de comando:

```bash
python main.py
```

- Para abrir a interface gráfica (se preferir):

```bash
python interface.py
```

## Estrutura do projeto
- [main.py](main.py) — orquestra o processamento
- [leitor_pdf.py](leitor_pdf.py) — extração de texto/dados dos PDFs
- [exportador_excel.py](exportador_excel.py) — salva resultados em CSV/Excel
- [interface.py](interface.py) — GUI baseada em CustomTkinter
- dados/
  - pdfs/ — PDFs de entrada
  - planilhas/ — arquivos gerados (ex.: alunos.csv)

## Publicação no GitHub
Comandos rápidos para publicar:

```bash
git init
git add .
git commit -m "Initial commit: add project files, README and requirements"
git branch -M main
git remote add origin <URL-do-seu-repositorio>
git push -u origin main
```

Substitua `<URL-do-seu-repositorio>` pela URL do repositório que você criar no GitHub.

## Licença
Sugestão: MIT (adicione um arquivo `LICENSE` se desejar).

## Observações
- O arquivo `requirements.txt` contém as dependências identificadas no código: `pandas`, `pypdf` e `customtkinter`.
