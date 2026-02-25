import json
import os



def mostrar_sep(texto):
    for pasta, ext in texto['sep'].items():
        if pasta != 'Outros':
            print(f'{pasta} - {ext}')

def mudar_sep(texto):
     while True:
        print('='*40)
        print('Personalizar separação')
        print('(1) Limpar todos os dados')
        print('(2) Adicionar nova separação')
        print('(3) Editar/Excluir separação')
        print('(0) Sair')
        print('='*40)
        escolha = int(input(" "))
        match escolha:
            case 1:
                limpar()
                texto['sep'] = {"Outros": []}
            case 2:
                limpar()
                mostrar_sep(texto)
                pasta = input('Digite o nome da nova separação: ')
                lista = input('Digite as extensões dela: ').split()
                texto['sep'][pasta] = lista
            case 3:
                limpar()
                mostrar_sep(texto)
                pasta = input('Digite o nome da separação para editar: ')
                lista = input('Digite as extensões dela: (0 para remover)').split()
                if lista == ['0']:
                    del(texto['sep'][pasta])
                else:
                    texto['sep'][pasta] = lista
            case 0:
                 break


def limpar():
    os.system('cls')


def mudar_pasta(texto):
    path_novo = input('Digite a pasta a ser monitorada (Ex: "C:/Users/usuario/OneDrive/Área de Trabalho/"): ')
    texto['path'] = path_novo

def mostrar(texto):
    print(f'Pasta monitorada: {texto["path"]}\n')
    print(f'Separação atual:')
    for pasta, ext in texto['sep'].items():
        if pasta != 'Outros':
            print(f'{pasta} - {ext}')

def configurar(data):
    while True:
        print('='*40)
        print('Menu de configuração')
        print('(1) Visualizar config atual')
        print('(2) Mudar pasta monitorada')
        print('(3) Mudar separação dos arquivos')
        print('(0) Sair')
        print('='*40)
        escolha = int(input(" "))
        match escolha:
            case 1:
                limpar()
                mostrar(data)
            case 2:
                limpar()
                mudar_pasta(data)
            case 3:
                limpar()
                mudar_sep(data)
            case 0:
                escolha2 = input('Deseja salvar as alterações?(s/n): ')
                if escolha2 =='s':
                    with open("Organizador-Arquivos/config.json","w",encoding="utf-8") as arq:
                        json.dump(data, arq, indent=4, ensure_ascii=False)
                break

