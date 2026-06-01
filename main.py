import os
from time import sleep
from dados import carregar_ativos
from ativos import (
    cadastrar_ativo,
    consultar_ativo,
    atualizar_ativo,
    excluir_ativo
)
from vulnerabilidades import (
    cadastrar_vulnerabilidade,
    visualizar_vulnerabilidades
)


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


ativos = carregar_ativos()

while True:
    limpar_tela()
    
    print('\033[31m\n          MENU\n--------------------------\033[0m\n')
    print('1 - Cadastrar ativo')
    print('2 - Consultar ativo')
    print('3 - Atualizar ativo')
    print('4 - Excluir ativo')
    print('5 - Cadastrar vulnerabilidade')
    print('6 - Ver vulnerabilidades')
    print('7 - Sair\n')

    opcao = input('Escolha: ')

    if opcao == '1':
        cadastrar_ativo(ativos)
        sleep(3)  

    elif opcao == '2':
        consultar_ativo(ativos)
        sleep(4)  

    elif opcao == '3':
        atualizar_ativo(ativos)
        sleep(3)

    elif opcao == '4':
        excluir_ativo(ativos)
        sleep(3)

    elif opcao == '5':
        cadastrar_vulnerabilidade(ativos)
        sleep(3)

    elif opcao == '6':
        visualizar_vulnerabilidades(ativos)
        sleep(4)

    elif opcao == '7':
        print('Saindo do sistema...')
        sleep(1)
        break

    else:
        print('Opção inválida. Tente novamente.')
        sleep(2)