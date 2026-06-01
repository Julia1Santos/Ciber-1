from dados import salvar_ativos


def cadastrar_vulnerabilidades(ativos):
    id_ativo = input('ID do ativo: ')

    if id_ativo not in ativos:
        print('Ativo não encontrado.')
        return

    ativo = ativos[id_ativo]

    descricao = input('Descrição: ')
    categoria = input('Categoria: ')
    severidade = input('Severidade: ')
    status = input('Status: ')

    vulnerabilidade = {
        'descricao': descricao,
        'categoria': categoria,
        'severidade': severidade,
        'status': status
    }

    ativo['vulnerabilidades'].append(vulnerabilidade)
    salvar_ativos(ativos)
    print('Vulnerabilidade cadastrada!')


def visualizar_vulnerabilidades(ativos):
    id_ativo = input('ID do ativo: ')

    
    for ativo in ativos.values():
        if str(ativo['id']) == id_ativo:
            if len(ativo['vulnerabilidades']) == 0:
                print('Sem vulnerabilidades cadastradas.')
                return

            for v in ativo['vulnerabilidades']:
                print('\n' + '-' * 40)
                print(f"Descrição: {v['descricao']}")
                print(f"Categoria: {v['categoria']}")
                print(f"Severidade: {v['severidade']}")
                print(f"Status: {v['status']}")
            return

    print('Ativo não encontrado.')


def cadastrar_vulnerabilidade(ativos):
    id_ativo = input('ID do ativo: ')
    ativo_encontrado = None 

    for ativo in ativos.values():
        if str(ativo['id']) == id_ativo:
            ativo_encontrado = ativo
            break

    if ativo_encontrado is None:
        print('Ativo não encontrado.')
        return

    print('''
=== TIPO DE ATIVO ===

1 - Notebook
2 - Software
3 - Servidor
4 - Roteador
''')

    tipo = input('Escolha o tipo: ')
    vulnerabilidades = {}

    if tipo == '1':
        vulnerabilidades = {
            '1': {
                'vulnerabilidade': 'Senha fraca',
                'categoria': 'Autenticação',
                'severidade': 'Alta'
            },
            '2': {
                'vulnerabilidade': 'Sem antivírus',
                'categoria': 'Malware',
                'severidade': 'Alta'
            },
            '3': {
                'vulnerabilidade': 'Sistema desatualizado',
                'categoria': 'Atualização',
                'severidade': 'Média'
            }
        }

    elif tipo == '2':
        vulnerabilidades = {
            '1': {
                'vulnerabilidade': 'Licença expirada',
                'categoria': 'Conformidade',
                'severidade': 'Baixa'
            },
            '2': {
                'vulnerabilidade': 'Falta de atualização',
                'categoria': 'Atualização',
                'severidade': 'Média'
            },
            '3': {
                'vulnerabilidade': 'Senha padrão',
                'categoria': 'Autenticação',
                'severidade': 'Alta'
            }
        }

    elif tipo == '3':
        vulnerabilidades = {
            '1': {
                'vulnerabilidade': 'Backup desatualizado',
                'categoria': 'Disponibilidade',
                'severidade': 'Alta'
            },
            '2': {
                'vulnerabilidade': 'Porta aberta indevida',
                'categoria': 'Rede',
                'severidade': 'Alta'
            },
            '3': {
                'vulnerabilidade': 'Falta de monitoramento',
                'categoria': 'Infraestrutura',
                'severidade': 'Média'
            }
        }

    elif tipo == '4':
        vulnerabilidades = {
            '1': {
                'vulnerabilidade': 'Senha padrão',
                'categoria': 'Autenticação',
                'severidade': 'Alta'
            },
            '2': {
                'vulnerabilidade': 'Firmware desatualizado',
                'categoria': 'Atualização',
                'severidade': 'Média'
            },
            '3': {
                'vulnerabilidade': 'Wi-Fi sem criptografia',
                'categoria': 'Rede',
                'severidade': 'Alta'
            }
        }
    else:
        print('Tipo inválido.')
        return

    print('\n=== VULNERABILIDADES DISPONÍVEIS ===\n')
    for codigo, dados in vulnerabilidades.items():
        print(f"{codigo} - {dados['vulnerabilidade']}")

    escolha = input('\nEscolha a vulnerabilidade: ')

    if escolha not in vulnerabilidades:
        print('Opção inválida.')
        return

    print('''
=== STATUS ===

1 - Ativo
2 - Em andamento
3 - Corrigida
4 - Aceita como risco
''')

    status_opcao = input('Escolha o status: ')

    status_dict = {
        '1': 'Ativo',
        '2': 'Em andamento',
        '3': 'Corrigida',
        '4': 'Aceita como risco'
    }

    if status_opcao not in status_dict:
        print('Status inválido.')
        return

    vulnerabilidade_escolhida = vulnerabilidades[escolha]

    nova_vulnerabilidade = {
        'descricao': vulnerabilidade_escolhida['vulnerabilidade'],
        'categoria': vulnerabilidade_escolhida['categoria'],
        'severidade': vulnerabilidade_escolhida['severidade'],
        'status': status_dict[status_opcao]
    }

    ativo_encontrado['vulnerabilidades'].append(nova_vulnerabilidade)
    salvar_ativos(ativos)
    print('\nVulnerabilidade cadastrada com sucesso!')


