usuarios = {
    'usuario1': {'senha': 'senha1', 'nome': 'usuario 1'},
    'usuario2': {'senha': 'senha2', 'nome': 'usuario 2'}
}

def fazer_login(usuario, senha):

    if usuario in usuarios and usuarios[usuario]['senha'] == senha:
        return True, usuarios[usuario]['nome']
    else:
        return False, None


usuario_input = input('Digite seu usuário: ')
senha_input = input('Digite sua senha: ')

autenticado, nome_usuario = fazer_login(usuario_input, senha_input)

if autenticado:
    print(f"Bem-vindo, {nome_usuario}!")
else:
    print('Usuário ou senha incorretos')

-----------------------------------------------------------------------------------------------------------------------------------------------------------------------
Codigo atualizado

import json

ARQUIVO = "usuarios.json"

# 🔹 salvar no JSON
def salvar_usuarios(usuarios):
    with open(ARQUIVO, "w") as f:
        json.dump(usuarios, f, indent=4)

# 🔹 carregar do JSON
def carregar_usuarios():
    try:
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

# 🔹 validação da senha
def senha_valida(senha):
    return senha.isalpha() or senha.isdigit()

# 🔹 dados iniciais
usuarios = carregar_usuarios()

# se o arquivo estiver vazio, cria dados padrão
if not usuarios:
    usuarios = {
        'usuario1': {'senha': 'senha1', 'nome': 'usuario 1'},
        'usuario2': {'senha': 'senha2', 'nome': 'usuario 2'}
    }
    salvar_usuarios(usuarios)


def fazer_login(usuario, senha):
    # 🔥 valida senha antes de verificar login
    if not senha_valida(senha):
        print("Erro: a senha deve conter apenas letras OU apenas números.")
        return False, None

    if usuario in usuarios and usuarios[usuario]['senha'] == senha:
        return True, usuarios[usuario]['nome']
    else:
        return False, None


# 🔹 entrada de dados
usuario_input = input('Digite seu usuário: ')
senha_input = input('Digite sua senha: ')

autenticado, nome_usuario = fazer_login(usuario_input, senha_input)

if autenticado:
    print(f"Bem-vindo, {nome_usuario}!")
else:
    print('Usuário ou senha incorretos')
