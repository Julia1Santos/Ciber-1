import json

ARQUIVO = 'ativos.json'


def carregar_ativos():
    try:
        with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print('Erro no arquivo JSON. Iniciando dicionário vazio.')
        return {}


def salvar_ativos(ativos):
    with open(ARQUIVO, 'w', encoding='utf-8') as arquivo:
        json.dump(ativos, arquivo, indent=4, ensure_ascii=False)