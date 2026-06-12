import random

NUM_LINHAS = 10
NUM_COLUNAS = 10
QTD_NAVIOS = 5


def criar_tabuleiro():
    tabuleiro = []
    for _ in range(NUM_LINHAS):
        tabuleiro.append(['~'] * NUM_COLUNAS)
    return tabuleiro


def escolher_tamanho_tabuleiro():
    global NUM_LINHAS, NUM_COLUNAS
    while True:
        print("Escolha o tamanho do tabuleiro:")
        print("1 - 5x10 (linhas A-E, colunas 1-10)")
        print("2 - 10x10 (linhas A-J, colunas 1-10)")
        escolha = input("Digite 1 ou 2: ").strip()
        if escolha == '1':
            NUM_LINHAS = 5
            NUM_COLUNAS = 10
            return
        if escolha == '2':
            NUM_LINHAS = 10
            NUM_COLUNAS = 10
            return
        print("Opcao invalida. Tente novamente.")


def exibir_tabuleiros(tab_jogador_feedback, tab_computador_feedback, navios_jog, navios_comp):
    print("\n" + "="*50)
    print(f"TABULEIRO DO COMPUTADOR (Navios restantes: {navios_comp})")
    print("   " + " ".join(f"{i+1:2d}" for i in range(NUM_COLUNAS)))
    letra_codigo = ord('A')
    for linha in tab_computador_feedback:
        print(f" {chr(letra_codigo)}  " + "  ".join(linha))
        letra_codigo += 1

    print("-" * 50)

    print(f"SEU TABULEIRO (Navios restantes: {navios_jog})")
    print("   " + " ".join(f"{i+1:2d}" for i in range(NUM_COLUNAS)))
    letra_codigo = ord('A')
    for linha in tab_jogador_feedback:
        print(f" {chr(letra_codigo)}  " + "  ".join(linha))
        letra_codigo += 1
    print("="*50 + "\n")


def obter_indices(coordenada):
    if len(coordenada) < 2 or len(coordenada) > 3:
        return None, None

    letra = coordenada[0].upper()
    str_coluna = coordenada[1:]

    if not str_coluna.isdigit():
        return None, None

    linha = ord(letra) - ord('A')
    coluna = int(str_coluna) - 1

    if 0 <= linha < NUM_LINHAS and 0 <= coluna < NUM_COLUNAS:
        return linha, coluna
    return None, None


def posicionar_navios_jogador(tab_jogador):
    max_letra = chr(ord('A') + NUM_LINHAS - 1)
    print(f"--- FASE DE POSICIONAMENTO: Insira seus {QTD_NAVIOS} navios ---")
    navios_posicionados = 0
    while navios_posicionados < QTD_NAVIOS:
        coordenada = input(f"Digite a posicao do navio {navios_posicionados + 1} (Ex: A5): ").strip()
        linha, coluna = obter_indices(coordenada)

        if linha is None or coluna is None:
            print(f"Posicao invalida! Use letras A-{max_letra} e numeros 1-{NUM_COLUNAS}.")
            continue

        if tab_jogador[linha][coluna] == 'N':
            print("Ja existe um navio nessa coordenada. Escolha outra.")
            continue

        tab_jogador[linha][coluna] = 'N'
        navios_posicionados += 1
    print("\n✅ Todos os seus navios foram posicionados com sucesso!")


def posicionar_navios_computador(tab_computador):
    navios_posicionados = 0
    while navios_posicionados < QTD_NAVIOS:
        linha = random.randint(0, NUM_LINHAS - 1)
        coluna = random.randint(0, NUM_COLUNAS - 1)

        if tab_computador[linha][coluna] != 'N':
            tab_computador[linha][coluna] = 'N'
            navios_posicionados += 1


def ataque_jogador(tab_computador_posicoes, tab_computador_feedback):
    while True:
        coordenada = input("Sua vez de atacar! Digite a coordenada (Ex: F3): ").strip()
        linha, coluna = obter_indices(coordenada)

        if linha is None or coluna is None:
            print("Posicao invalida! Tente novamente.")
            continue

        if tab_computador_feedback[linha][coluna] in ['X', 'O']:
            print("Voce ja atacou essa posicao anteriormente. Escolha outra.")
            continue

        if tab_computador_posicoes[linha][coluna] == 'N':
            print("\n💥 FOGO! Você acertou e afundou uma embarcação inimiga!")
            tab_computador_feedback[linha][coluna] = 'X'
            return True
        else:
            print("\n💧 ÁGUA! Você não acertou nada.")
            tab_computador_feedback[linha][coluna] = 'O'
            return False


def ataque_computador(tab_jogador_posicoes, tab_jogador_feedback):
    while True:
        linha = random.randint(0, NUM_LINHAS - 1)
        coluna = random.randint(0, NUM_COLUNAS - 1)

        if tab_jogador_feedback[linha][coluna] in ['X', 'O']:
            continue

        letra_linha = chr(65 + linha)
        print(f"O Computador ataca a posicao: {letra_linha}{coluna + 1}")

        if tab_jogador_posicoes[linha][coluna] == 'N':
            print("💥 Alerta! O computador acertou uma de suas embarcações!")
            tab_jogador_feedback[linha][coluna] = 'X'
            return True
        else:
            print("💧 O computador acertou a água.")
            tab_jogador_feedback[linha][coluna] = 'O'
            return False


def main():
    escolher_tamanho_tabuleiro()

    tab_jogador_posicoes = criar_tabuleiro()
    tab_jogador_feedback = criar_tabuleiro()
    tab_computador_posicoes = criar_tabuleiro()
    tab_computador_feedback = criar_tabuleiro()

    navios_jogador = QTD_NAVIOS
    navios_computador = QTD_NAVIOS

    posicionar_navios_jogador(tab_jogador_posicoes)
    posicionar_navios_computador(tab_computador_posicoes)

    print("\nPosicionamento finalizado. Tabuleiros (apenas feedback):")
    exibir_tabuleiros(tab_jogador_feedback, tab_computador_feedback, navios_jogador, navios_computador)

    turno = random.randint(0, 1)
    if turno == 0:
        print("\n🎲 Sorteio realizado: Você começa jogando!")
    else:
        print("\n🎲 Sorteio realizado: O Computador começa jogando!")

    while navios_jogador > 0 and navios_computador > 0:
        exibir_tabuleiros(tab_jogador_feedback, tab_computador_feedback, navios_jogador, navios_computador)

        if turno == 0:
            acertou = ataque_jogador(tab_computador_posicoes, tab_computador_feedback)
            if acertou:
                navios_computador -= 1
                print(f"Navios do Computador restantes: {navios_computador}")
            turno = 1
        else:
            acertou = ataque_computador(tab_jogador_posicoes, tab_jogador_feedback)
            if acertou:
                navios_jogador -= 1
                print(f"Seus navios restantes: {navios_jogador}")
            turno = 0

    exibir_tabuleiros(tab_jogador_feedback, tab_computador_feedback, navios_jogador, navios_computador)

    if navios_computador == 0:
        print("\n🏆 PARABÉNS! Você afundou toda a frota inimiga e venceu o jogo!")
    else:
        print("\n💀 FIM DE JOGO! O computador afundou toda a sua frota. Vitória da máquina!")

    print("\n" + "="*50)
    print("Obrigado por jogar a nossa versao de Batalha Naval!")
    print("Trabalho desenvolvido por:")
    print("- Pedro Henrique Hara Bialy")
    print("- Yasmin Edigio")
    print("="*50)


if __name__ == "__main__":
    main()
