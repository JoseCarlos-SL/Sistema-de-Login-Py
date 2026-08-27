import customtkinter as ctk

#Configuração da aparência
ctk.set_appearance_mode('dark')

#Criação das funções de funcionalidade
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    #Verificar se o usuario é "Jose" e a senha "abc123"
    if usuario == 'Jose' and senha == 'abc123':
        resultado_login.configure(text='Login feito com sucesso!',text_color='green')
    else:
        resultado_login.configure(text='Login incorreto', text_color='red')


#Criação da janela principal
app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('300x300')
#Criação dos campos
#Label
label_usuario = ctk.CTkLabel(app,text = 'Usuário')
label_usuario.pack(pady=10)
#Entry
campo_usuario = ctk.CTkEntry(app,placeholder_text='Digite seu usuário')
campo_usuario.pack(pady=10)


#Label
label_senha = ctk.CTkLabel(app,text = 'Senha')
label_senha.pack(pady=10)
#Entry
campo_senha = ctk.CTkEntry(app,placeholder_text='Digite sua Senha')
campo_senha.pack(pady=10)
#button
botao_login = ctk.CTkButton(app,text='Login',command=validar_login)
botao_login.pack(pady=10)
#campo feedback de login
resultado_login = ctk.CTkLabel(app,text='')
resultado_login.pack(pady=10)
app.mainloop()