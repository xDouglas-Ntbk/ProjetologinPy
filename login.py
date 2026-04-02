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
