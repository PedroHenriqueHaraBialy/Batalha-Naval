import random

LINHAS = 5
COLUNAS = 10
NUM_EMBARCACOES = 5


def criar_tabuleiro():
    tabuleiro = []
    for i in range(LINHAS):
        linha = []
        for j in range(COLUNAS):
            linha.append(0)
        tabuleiro.append(linha)
    return tabuleiro


def posicionar_embarcacoes_jogador(tabuleiro):
    print("\nVamos posicionar suas embarcações!")
    quantidade = 0
    while quantidade < NUM_EMBARCACOES:
        print(f"\nEmbarcação {quantidade + 1} de {NUM_EMBARCACOES}")
        linha = int(input("Digite a linha (0 a 4): "))
        coluna = int(input("Digite a coluna (0 a 9): "))

        if linha < 0 or linha >= LINHAS or coluna < 0 or coluna >= COLUNAS:
            print("Posição inválida! Tente novamente.")
        elif tabuleiro[linha][coluna] == 1:
            print("Já existe uma embarcação nessa posição! Tente novamente.")
        else:
            tabuleiro[linha][coluna] = 1
            quantidade += 1
            print("Embarcação posicionada com sucesso!")


def posicionar_embarcacoes_computador(tabuleiro):
    quantidade = 0
    while quantidade < NUM_EMBARCACOES:
        linha = random.randint(0, LINHAS - 1)
        coluna = random.randint(0, COLUNAS - 1)

        if tabuleiro[linha][coluna] == 0:
            tabuleiro[linha][coluna] = 1
            quantidade += 1


def exibir_tabuleiro(tabuleiro):
    for linha in tabuleiro:
        print(linha)


def exibir_jogo(tab_computador_visivel, tab_jogador_visivel, embarcacoes_computador, embarcacoes_jogador):
    print("\nTabuleiro do Computador")
    exibir_tabuleiro(tab_computador_visivel)
    print("-" * 40)
    print(f"Embarcações restantes: {embarcacoes_computador}")

    print("\nTabuleiro do Jogador")
    exibir_tabuleiro(tab_jogador_visivel)
    print("-" * 40)
    print(f"Embarcações restantes: {embarcacoes_jogador}")


def jogada_jogador(tab_computador_real, tab_computador_visivel, embarcacoes_computador):
    print("\nSua vez de atacar!")
    valido = False
    while not valido:
        linha = int(input("Qual linha deseja atacar? "))
        coluna = int(input("Qual coluna deseja atacar? "))

        if linha < 0 or linha >= LINHAS or coluna < 0 or coluna >= COLUNAS:
            print("Posição inválida! Tente novamente.")
        elif tab_computador_visivel[linha][coluna] != 0:
            print("Você já atirou nessa posição! Tente novamente.")
        else:
            valido = True

    if tab_computador_real[linha][coluna] == 1:
        tab_computador_visivel[linha][coluna] = "X"
        embarcacoes_computador -= 1
        print("\nParabéns! Você acertou!")
        print(f"Embarcações restantes do computador: {embarcacoes_computador}")
    else:
        tab_computador_visivel[linha][coluna] = "O"
        print("\nNão foi dessa vez!")

    return embarcacoes_computador


def jogada_computador(tab_jogador_real, tab_jogador_visivel, embarcacoes_jogador):
    print("\nVez do computador atacar!")
    valido = False
    while not valido:
        linha = random.randint(0, LINHAS - 1)
        coluna = random.randint(0, COLUNAS - 1)

        if tab_jogador_visivel[linha][coluna] == 0:
            valido = True

    print(f"Computador escolheu a linha {linha}")
    print(f"Computador escolheu a coluna {coluna}")

    if tab_jogador_real[linha][coluna] == 1:
        tab_jogador_visivel[linha][coluna] = "X"
        embarcacoes_jogador -= 1
        print("Computador acertou!")
    else:
        tab_jogador_visivel[linha][coluna] = "O"
        print("Computador errou!")

    return embarcacoes_jogador


def main():
    print("-" * 40)
    print("Bem vindo ao Batalha Naval!")

    tab_computador_real = criar_tabuleiro()
    tab_jogador_real = criar_tabuleiro()

    tab_computador_visivel = criar_tabuleiro()
    tab_jogador_visivel = criar_tabuleiro()

    posicionar_embarcacoes_jogador(tab_jogador_real)
    posicionar_embarcacoes_computador(tab_computador_real)

    embarcacoes_computador = NUM_EMBARCACOES
    embarcacoes_jogador = NUM_EMBARCACOES

    exibir_jogo(tab_computador_visivel, tab_jogador_visivel, embarcacoes_computador, embarcacoes_jogador)

    while embarcacoes_computador > 0 and embarcacoes_jogador > 0:
        embarcacoes_computador = jogada_jogador(tab_computador_real, tab_computador_visivel, embarcacoes_computador)

        if embarcacoes_computador == 0:
            break

        embarcacoes_jogador = jogada_computador(tab_jogador_real, tab_jogador_visivel, embarcacoes_jogador)

        exibir_jogo(tab_computador_visivel, tab_jogador_visivel, embarcacoes_computador, embarcacoes_jogador)

    exibir_jogo(tab_computador_visivel, tab_jogador_visivel, embarcacoes_computador, embarcacoes_jogador)

    print("\n" + "-" * 40)
    if embarcacoes_computador == 0:
        print("Parabéns! Você afundou todas as embarcações do inimigo!")
    else:
        print("Suas embarcações foram afundadas! O computador venceu!")

    print("Jogo desenvolvido por: Pedro e Yasmim.")
    print("Obrigado por jogar nosso jogo!")


main()
