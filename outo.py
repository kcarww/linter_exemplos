from datetime import datetime, timedelta
import json
import os
import sys

import requests


class MinhaClasse:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def metodo1(self):
        if self.idade > 18:
            print("Maior de idade")
        else:
            print("Menor de idade")


def funcao_global(x, y, z):
    resultado = x + y * z
    if resultado > 100:
        return resultado
    else:
        return None


dados = [1, 2, 3, 4, 5]
for i in dados:
    if i % 2 == 0:
        print(f"Par: {i}")
    else:
        print(f"Ímpar: {i}")

try:
    arquivo = open("teste.txt", "r")
    conteudo = arquivo.read()
    arquivo.close()
except FileNotFoundError:
    print("Arquivo não encontrado")
except Exception as e:
    print(f"Erro: {e}")


def funcao_complexa():
    lista_numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    lista_pares = [x for x in lista_numeros if x % 2 == 0]
    lista_impares = [x for x in lista_numeros if x % 2 != 0]

    dicionario = {"pares": lista_pares, "impares": lista_impares}
    return dicionario


def funcao_com_parametros_longos(
    parametro_um, parametro_dois, parametro_tres, parametro_quatro, parametro_cinco
):
    return (
        parametro_um
        + parametro_dois
        + parametro_tres
        + parametro_quatro
        + parametro_cinco
    )


lista_longa = [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    23,
    24,
    25,
]

dicionario_mal_formatado = {
    "chave1": "valor1",
    "chave2": "valor2",
    "chave3": "valor3",
    "chave4": "valor4",
}

if __name__ == "__main__":
    obj = MinhaClasse("João", 25)
    obj.metodo1()
    resultado = funcao_global(10, 5, 3)
    print(resultado)
    dados_processados = funcao_complexa()
    print(dados_processados)

    # Linha muito longa que deveria ser quebrada
    resultado_longo = funcao_com_parametros_longos(
        "param1", "param2", "param3", "param4", "param5"
    )
    print(resultado_longo)
