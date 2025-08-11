from datetime import datetime
from time import sleep
import random
import string
import os
import sys

print(f'🌸 \033[1;37;45m</> PROJETO GERADOR DE SENHAS - PROGRAME COMO UMA GAROTA </>\033[m🌸')

choices = input('''
----------------------------------------------
[1] - Se deseja criar a base da sua senha
[2] - Se deseja a criação de forma aleatória
----------------------------------------------               
Digite a opção desejada: ''')

if choices == '1':
    def generate_base_pass():
        characters = string.ascii_letters + string.digits + string.punctuation

        password = input('Digite a base da sua senha: ')
        password += random.choice(characters*2)
        password = ''.join(random.sample(password, len(password)))

        if len(password) < 6:
            print('ATENÇÃO!☝️ 🤓 O tamanho mínimo são 6 caracteres!')
            sys.exit(1)
        return password
    
    generated_password = generate_base_pass()
    print('Gerando senha...')
    sleep(3)


elif choices == '2':
    def generate_pass(size=12):
        characters = string.ascii_letters + string.digits + string.punctuation

        custom_size = input('''
---------------------------------------------------------
Deseja uma senha com tamanho diferente de 12 caractere?
\033[1;37;45m[s]\033[mim ou \033[1;37;45m[n]\033[mão
---------------------------------------------------------
Digite a opção desejada: ''').lower()

        if custom_size == 's':
            size = int(input('''
ATENÇÃO!
☝️ 🤓 O tamanho mínimo são 6 caracteres! 
Digite o tamanho desejado: '''))

        password = ''.join(
            random.choice(characters)
            for _ in range(size))
        return password
    
    generated_password = generate_pass()
    print('Gerando senha...')
    sleep(3)

print(f'Senha gerada: \033[32m{generated_password}\033[0m')

choices_save = input('''
Deseja salvar sua senha?
\033[1;37;45m[s]\033[mim ou \033[1;37;45m[n]\033[mão
Digite a opção desejada: ''').lower()

if choices_save == 's':
    path = os.curdir
    filepath = os.path.join(path, "base_save_password.log")
    timestamp = datetime.now().isoformat()
    user = os.getenv('USER', 'anonymous')

    with open(filepath, "a") as file_:
        file_.write(f"{timestamp} - {user} - {generated_password}\n")
    
    print('Salvando senha...')
    sleep(3)
    print(' \033[32mSenha salva!\033[0m')

elif choices_save != 'n':
    print('''
ATENÇÃO! 
☝️ 🤓 digite uma opção válida!''')