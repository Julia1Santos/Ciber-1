from dados import salvar_ativos
from tipos import TIPOS

def cadastrar_ativo(ativos):
    
    if ativos:
        id_ativo = max(int(k) for k in ativos.keys()) + 1
    else:
        id_ativo = 1

    nome = input('Nome: ')
    marca = input('Marca: ')
    modelo = input('Modelo: ')

    print('''
    1 - Notebook
    2 - Servidor
    3 - Roteador
    4 - Software
    ''')
    try:
        tipo = int(input('Tipo: '))
        tipo = TIPOS[tipo]
    except (ValueError, KeyError):
        print('Tipo inválido')
        return

    sistema = input('Sistema operacional: ')
    localizacao = input('Localização: ')
    responsavel = input('Responsavel: ')

    ativos[str(id_ativo)] = {
        'id': id_ativo,
        'nome': nome,
        'marca': marca,
        'modelo': modelo,
        'tipo': tipo,
        'sistema_operacional': sistema,
        'localizacao': localizacao,
        'responsavel': responsavel,
        'vulnerabilidades': []
    }

    salvar_ativos(ativos)
    print('Ativo cadastrado!')


def consultar_ativo(ativos):
    busca = input('Digite o ID ou nome: ')

    for ativo in ativos.values():
        if str(ativo['id']) == busca or ativo['nome'].lower() == busca.lower():
            print('\n' + '=' * 40)
           
            print(f'''ATIVO #{ativo['id']} - {ativo['nome']}''')
            print(f'''Marca: {ativo['marca']}''')
            print(f'''Modelo: {ativo['modelo']}''')
            print(f'''Responsavel: {ativo['responsavel']}''')
            print(f'''Localização: {ativo['localizacao']}''')

            if ativo['vulnerabilidades']:
                print('\nVulnerabilidades:')
                for v in ativo['vulnerabilidades']:
                    print(f"- {v['descricao']} ({v['status']})")
            else:
                print('\nVulnerabilidade: Nenhuma')

            print('=' * 40)
            return

    print('Ativo não encontrado.')


def atualizar_ativo(ativos):
    id_busca = input('ID do ativo: ')

    if id_busca in ativos:
        ativo = ativos[id_busca]

        print('\nSe não quiser mudar algo, só aperte Enter.\n')

        nome = input(f'''Nome ({ativo['nome']}): ''')
        marca = input(f'''Marca ({ativo['marca']}): ''')
        modelo = input(f'''Modelo ({ativo['modelo']}): ''')
        sistema = input(f'''Sistema ({ativo['sistema_operacional']}): ''')
        localizacao = input(f'''Localização ({ativo['localizacao']}): ''')
        responsavel = input(f'''Responsável ({ativo['responsavel']}): ''')
        tipo = input(f'''Tipo ({ativo['tipo']}): ''')

        if nome:
            ativo['nome'] = nome
        if marca:
            ativo['marca'] = marca
        if modelo:
            ativo['modelo'] = modelo
        if sistema:
            ativo['sistema_operacional'] = sistema
        if localizacao:
            ativo['localizacao'] = localizacao
        if responsavel:
            ativo['responsavel'] = responsavel
        if tipo:
            ativo['tipo'] = tipo

        salvar_ativos(ativos)
        print('Ativo updated!')
        return

    print('Ativo não encontrado.')


def excluir_ativo(ativos):
    id_excluir = input('ID: ')

    if id_excluir in ativos:
        del ativos[id_excluir]
        salvar_ativos(ativos)
        print('Excluído!')
    else:
        print('ID não encontrado.')

