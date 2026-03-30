##CODIGO APP.PY:

import urllib.request
import json
from models import Carro

ARQUIVO = "carros.json"


def salvar(lista):
    with open(ARQUIVO, "w") as f:
        json.dump([v.to_dict() for v in lista], f, indent=4)


def carregar():
    try:
        with open(ARQUIVO, "r") as f:
            dados = json.load(f)

        lista = []
        for d in dados:
            v = Carro(
                d["marca"],
                d["modelo"],
                d["ano"],
                d["cor"],
                d["logradouro"],
                d["bairro"],
                d["cidade"],
                d["estado"]
            )
            lista.append(v)

        return lista
    except:
        return []


def buscar_cep(cep):
    try:
        url = f"https://viacep.com.br/ws/{cep}/json/"
        resposta = urllib.request.urlopen(url)

        dados = json.loads(resposta.read().decode())

        if "erro" not in dados:
            return dados["logradouro"], dados["bairro"], dados["localidade"], dados["uf"]

    except:
        print("Erro ao buscar CEP")

    return None, None, None, None

def cadastrar(lista):
    marca = input("Marca: ")
    modelo = input("Modelo: ")
    ano = input("Ano: ")
    cor = input("Cor: ")

    cep = input("Digite o CEP: ")

    if len(cep) != 8 or not cep.isdigit():
        print("CEP inválido!")
        return

    logradouro, bairro, cidade, estado = buscar_cep(cep)

    if cidade:
        v = Carro(marca, modelo, ano, cor, logradouro, bairro, cidade, estado)
        lista.append(v)
        salvar(lista)
        print(f"Cadastrado! Cidade: {logradouro} - {bairro} - {cidade} - {estado}")
    else:
        print("CEP não encontrado!")


def listar(lista):
    if not lista:
        print("Nenhum carro cadastrado.")
        return

    for i, v in enumerate(lista, 1):
        print(f"\n{i} - {v.marca} {v.modelo} ({v.ano})")
        print(f"Cor: {v.cor}")
        print(f"{v.logradouro} - {v.bairro} - {v.cidade} - {v.estado}")
        print("-" * 30)


def menu():
    lista = carregar()

    while True:
        print("\n--- GERENCIAMENTO DE CARROS ---")
        print("1. Cadastrar Carro")
        print("2. Listar Carros")
        print("3. Buscar CEP")
        print("4. Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar(lista)

        elif opcao == "2":
            listar(lista)

        elif opcao == "3":
            cep = input("Digite o CEP: ")

            logradouro, bairro, cidade, estado = buscar_cep(cep)

            if cidade:
                print(f"Cidade: {logradouro} - {bairro} - {cidade} - {estado}")
            else:
                print("CEP não encontrado!")

        elif opcao == "4":
            break

        else:
            print("Opção inválida!")
menu()
