import customtkinter as ctk
from main import processar_pdfs

ctk.set_appearance_mode("dark")

def iniciar():
    processar_pdfs()
    status.configure(text="Matrículas processadas com sucesso!")

app = ctk.CTk()
app.geometry("450x300")
app.title("Sistema Automático de Matrículas")

titulo = ctk.CTkLabel(app, text="Automação de Matrículas", font=("Arial", 20))
titulo.pack(pady=30)

botao = ctk.CTkButton(app, text="Processar PDFs", command=iniciar)
botao.pack(pady=15)

status = ctk.CTkLabel(app, text="")
status.pack(pady=10)

app.mainloop()