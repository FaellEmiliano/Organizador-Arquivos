import  json
import pathlib as path
import organizador,config


arq = open("Organizador-Arquivos/config.json","r",encoding="utf-8")
jsonguerso = json.load(arq)

while True:
    print('='*40)
    print('Organizador de Arquivos')
    print('(1) Configurar organizador')
    print('(2) Executar script')
    print('(0) Sair')
    print('='*40)
    escolha = int(input(" "))
    match escolha:
        case 1:
            config.configurar(jsonguerso)
        case 2:
            organizador.organizar(jsonguerso)
        case 0:
            break






arq.close()