import random

def BuscaLocalIA():

    quantiapicos = 25

    picos = [random.randint(0, 100) for _ in range(quantiapicos)]

    posicao = random.randint(0, len(picos) - 1)

    print("Picos:", picos)
    print("Posição inicial:", posicao)
    print("Valor inicial:", picos[posicao])

    while True:

        posicao_final = posicao
        valor_final = picos[posicao]
        otimo_global = max(picos)

        for i in range(-1, 2):

            nova_posicao = posicao + i

            if nova_posicao in range(len(picos)):

                if picos[nova_posicao] > valor_final:

                    valor_final = picos[nova_posicao]
                    posicao_final = nova_posicao

                    if nova_posicao < posicao:
                        print("Subiu para a esquerda.")

                    elif nova_posicao > posicao:
                        print("Subiu para a direita.")

                    print("Nova posição:", nova_posicao)
                    print("Novo valor:", picos[nova_posicao])

        if posicao_final == posicao:
            print("Parou.")
            break

        posicao = posicao_final


    print(" ")
    print("Posição final:", posicao)
    print("Valor final:", picos[posicao])
    print(" ")
    print("Ótimo global dos picos:", otimo_global)

    if picos[posicao] == otimo_global:
        print("O ótimo local encontrado é também o ótimo global.")
    else:
        print("O ótimo local não coincidiu com o ótimo global.")

BuscaLocalIA()
