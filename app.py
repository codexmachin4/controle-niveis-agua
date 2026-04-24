from colorama import Fore, Style, init

# Inicializa o Colorama para funcionar corretamente no terminal
init(autoreset=True)

# Lista com as situações do reservatório
niveis_reservatorio = [
    "Muito baixo (critico)",
    "Baixo",
    "Medio",
    "Alto",
    "Muito alto (alerta)"
]

# Dicionario que mapeia nivel para cor (garantia de consistencia)
MAPEAMENTO_CORES = {
    1: Fore.RED,
    2: Fore.YELLOW,
    3: Fore.GREEN,
    4: Fore.CYAN,
    5: Fore.BLUE
}

# Simbolos ASCII para indicadores
SIMBOLO_CHECK = "[OK]"
SIMBOLO_ALERTA = "[!]"
SIMBOLO_ERRO = "[X]"
SIMBOLO_INFO = "[i]"
SIMBOLO_BARRA = "="
SIMBOLO_LINHA = "-"

def validar_lista():
    """
    Valida se a lista de niveis esta consistente (tamanho e posicoes).
    Retorna True se valida, False caso contrario.
    """
    if not niveis_reservatorio:
        print(Fore.RED + f"{SIMBOLO_ERRO} ERRO: A lista de niveis esta vazia!")
        return False

    if len(niveis_reservatorio) != 5:
        print(Fore.RED + f"{SIMBOLO_ERRO} ERRO: A lista deve ter exatamente 5 niveis. Atualmente tem {len(niveis_reservatorio)}")
        return False

    # Verifica se todos os elementos sao strings nao vazias
    for i, nivel in enumerate(niveis_reservatorio, start=1):
        if not isinstance(nivel, str) or not nivel.strip():
            print(Fore.RED + f"{SIMBOLO_ERRO} ERRO: O nivel {i} esta vazio ou nao e uma string valida!")
            return False

    return True

def definir_cor(nivel):
    """
    Define a cor da mensagem conforme o nivel informado.
    Inclui validacao do parametro.
    """
    if not isinstance(nivel, int):
        print(Fore.RED + f"{SIMBOLO_ERRO} ERRO: Nivel '{nivel}' nao e um numero inteiro!")
        return Style.RESET_ALL

    if nivel < 1 or nivel > 5:
        print(Fore.RED + f"{SIMBOLO_ERRO} ERRO: Nivel {nivel} invalido! Deve estar entre 1 e 5.")
        return Style.RESET_ALL

    return MAPEAMENTO_CORES.get(nivel, Style.RESET_ALL)

def verificar_correspondencia():
    """
    Verifica se cada nivel tem sua mensagem correspondente corretamente posicionada.
    Retorna lista de erros encontrados.
    """
    erros = []

    # Padrao esperado para cada posicao (usando ASCII sem acentos)
    padroes_esperados = {
        1: ["muito baixo", "critico", "crit"],
        2: ["baixo"],
        3: ["medio", "med"],
        4: ["alto"],
        5: ["muito alto", "alerta", "alt"]
    }

    for indice, mensagem in enumerate(niveis_reservatorio, start=1):
        mensagem_lower = mensagem.lower()
        padroes = padroes_esperados[indice]

        # Verifica se a mensagem contem pelo menos um dos padroes esperados
        corresponde = any(palavra in mensagem_lower for palavra in padroes)

        if not corresponde:
            erros.append(f"Nivel {indice}: '{mensagem}' nao corresponde ao padrao esperado para esta posicao")

    return erros

def desenhar_barra(caractere, tamanho, cor=None):
    """
    Desenha uma barra horizontal com caracteres ASCII.
    """
    barra = caractere * tamanho
    if cor:
        return cor + barra + Style.RESET_ALL
    return barra

def desenhar_nivel_barras(nivel, percentual):
    """
    Desenha uma representacao grafica do nivel usando barras ASCII.
    """
    barras_cheias = int(percentual / 10)  # 10 barras = 100%
    barras_vazias = 10 - barras_cheias

    # Simbolos ASCII para barras
    BARRA_CHEIA = "#"
    BARRA_VAZIA = "."

    barra_visual = BARRA_CHEIA * barras_cheias + BARRA_VAZIA * barras_vazias

    # Define cor da barra conforme nivel
    if nivel <= 2:
        cor_barra = Fore.RED
    elif nivel == 3:
        cor_barra = Fore.YELLOW
    else:
        cor_barra = Fore.GREEN

    return f"{cor_barra}[{barra_visual}]{Style.RESET_ALL} {percentual}%"

def exibir_situacao_reservatorio():
    """
    Exibe todos os niveis do reservatorio com suas respectivas cores.
    Inclui validacoes antes da exibicao.
    """
    # Cabecalho com borda ASCII
    print(desenhar_barra(SIMBOLO_BARRA, 70))
    print(Fore.CYAN + " " * 15 + "SISTEMA DE MONITORAMENTO DO RESERVATORIO")
    print(desenhar_barra(SIMBOLO_BARRA, 70))

    # VALIDACAO 1: Verificar integridade da lista
    if not validar_lista():
        print(Fore.RED + f"{SIMBOLO_ERRO} Sistema nao pode ser executado devido a erros na lista!")
        return

    # VALIDACAO 2: Verificar correspondencia das mensagens
    erros_correspondencia = verificar_correspondencia()
    if erros_correspondencia:
        print(Fore.YELLOW + f"\n{SIMBOLO_ALERTA} ATENCAO: Inconsistencias detectadas!\n")
        for erro in erros_correspondencia:
            print(Fore.YELLOW + f"  {SIMBOLO_ALERTA} {erro}")
        print(Fore.YELLOW + f"\n{SIMBOLO_INFO} Continuando com a exibicao, mas os dados podem estar incorretos.\n")

    # Tabela principal com bordas ASCII
    print(desenhar_barra(SIMBOLO_LINHA, 70))
    print(f"{'NIVEL':<6} | {'SITUACAO':<35} | {'STATUS':<8} | {'NIVEL (%)':<10}")
    print(desenhar_barra(SIMBOLO_LINHA, 70))

    # Mapeamento de niveis para percentuais de agua
    percentuais = {
        1: 10,   # 10% - Muito baixo
        2: 30,   # 30% - Baixo
        3: 60,   # 60% - Medio
        4: 85,   # 85% - Alto
        5: 98    # 98% - Muito alto
    }

    for indice, mensagem in enumerate(niveis_reservatorio, start=1):
        cor = definir_cor(indice)

        # Verifica se o indice e compativel com o nivel esperado
        nivel_extraido = extrair_nivel_da_mensagem(mensagem)

        # Indicador visual de consistencia (ASCII puro)
        if nivel_extraido == indice:
            indicador = SIMBOLO_CHECK
            cor_indicador = Fore.GREEN
        elif nivel_extraido is None:
            indicador = SIMBOLO_INFO
            cor_indicador = Fore.YELLOW
        else:
            indicador = SIMBOLO_ALERTA
            cor_indicador = Fore.RED

        # Desenha barra grafica do nivel
        percentual = percentuais[indice]
        barra_grafica = desenhar_nivel_barras(indice, percentual)

        # Formata a linha da tabela
        print(f"{cor}Nivel {indice:<3} {Style.RESET_ALL}| {cor}{mensagem:<35}{Style.RESET_ALL} | {cor_indicador}{indicador:<8}{Style.RESET_ALL} | {barra_grafica}")

    print(desenhar_barra(SIMBOLO_LINHA, 70))

    # Exibe legenda de cores
    print("\n" + desenhar_barra(SIMBOLO_BARRA, 70))
    print(Fore.CYAN + " " * 25 + "LEGENDA DE CORES E STATUS")
    print(desenhar_barra(SIMBOLO_BARRA, 70))
    print(f"{Fore.RED}{SIMBOLO_INFO} Nivel 1: Muito baixo (critico)     - Situacao CRITICA")
    print(f"{Fore.YELLOW}{SIMBOLO_INFO} Nivel 2: Baixo                     - Situacao DE ATENCAO")
    print(f"{Fore.GREEN}{SIMBOLO_CHECK} Nivel 3: Medio                    - Situacao NORMAL")
    print(f"{Fore.CYAN}{SIMBOLO_INFO} Nivel 4: Alto                      - Situacao ELEVADA")
    print(f"{Fore.BLUE}{SIMBOLO_ALERTA} Nivel 5: Muito alto (alerta)        - Situacao DE ALERTA")

    # Explicacao dos simbolos
    print(desenhar_barra(SIMBOLO_LINHA, 70))
    print(f"{Fore.WHITE}SIMBOLOS:")
    print(f"  {Fore.GREEN}{SIMBOLO_CHECK} - Mensagem correta para o nivel")
    print(f"  {Fore.YELLOW}{SIMBOLO_INFO} - Nao foi possivel verificar")
    print(f"  {Fore.RED}{SIMBOLO_ALERTA} - Possivel inconsistencia")
    print(f"  {Fore.CYAN}[##########] - Barra de nivel (# = agua cheia, . = agua vazia)")

    print(desenhar_barra(SIMBOLO_BARRA, 70))
    print(Fore.CYAN + "Monitoramento finalizado." + Style.RESET_ALL)
    print(desenhar_barra(SIMBOLO_BARRA, 70))

    # Resumo final
    if erros_correspondencia:
        print(Fore.RED + f"\n{SIMBOLO_ERRO} Foram encontrados {len(erros_correspondencia)} inconsistências.")
        print(Fore.CYAN + f"{SIMBOLO_INFO} Sugestao: Revise o conteudo da lista 'niveis_reservatorio'.")

def extrair_nivel_da_mensagem(mensagem):
    """
    Tenta extrair o nivel numerico da mensagem.
    Retorna o numero do nivel (1-5) ou None se nao conseguir identificar.
    """
    mensagem_lower = mensagem.lower()

    if "muito baixo" in mensagem_lower or "critico" in mensagem_lower or "crit" in mensagem_lower:
        return 1
    elif "baixo" in mensagem_lower and "muito" not in mensagem_lower:
        return 2
    elif "medio" in mensagem_lower or "med" in mensagem_lower:
        return 3
    elif "alto" in mensagem_lower and "muito" not in mensagem_lower:
        return 4
    elif "muito alto" in mensagem_lower or "alerta" in mensagem_lower or "alt" in mensagem_lower:
        return 5

    return None  # Nao foi possivel identificar

def testar_consistencia():
    """
    Funcao de teste que verifica se a lista atual esta consistente.
    """
    print("\n" + desenhar_barra(SIMBOLO_LINHA, 50))
    print(Fore.CYAN + f"{SIMBOLO_INFO} EXECUTANDO TESTE DE CONSISTENCIA...")
    print(desenhar_barra(SIMBOLO_LINHA, 50))

    if validar_lista():
        print(f"{Fore.GREEN}{SIMBOLO_CHECK} Lista valida (tamanho e formato corretos)")
    else:
        print(f"{Fore.RED}{SIMBOLO_ERRO} Lista invalida")

    erros = verificar_correspondencia()
    if not erros:
        print(f"{Fore.GREEN}{SIMBOLO_CHECK} Todas as mensagens correspondem corretamente as suas posicoes")
    else:
        print(f"{Fore.RED}{SIMBOLO_ERRO} Problemas encontrados:")
        for erro in erros:
            print(f"  {Fore.YELLOW}{SIMBOLO_ALERTA} {erro}")

    print(desenhar_barra(SIMBOLO_LINHA, 50))

def menu_principal():
    """
    Exibe menu principal com opcoes (usando apenas ASCII).
    """
    while True:
        print("\n" + desenhar_barra(SIMBOLO_BARRA, 50))
        print(Fore.CYAN + " " * 15 + "MENU PRINCIPAL")
        print(desenhar_barra(SIMBOLO_BARRA, 50))
        print(f"{Fore.GREEN}1{Fore.WHITE} - Monitorar reservatorio")
        print(f"{Fore.GREEN}2{Fore.WHITE} - Executar teste de consistencia")
        print(f"{Fore.GREEN}3{Fore.WHITE} - Sair")
        print(desenhar_barra(SIMBOLO_BARRA, 50))

        opcao = input(Fore.CYAN + f"{SIMBOLO_INFO} Escolha uma opcao (1-3): " + Style.RESET_ALL)

        if opcao == "1":
            exibir_situacao_reservatorio()
            input(f"\n{SIMBOLO_INFO} Pressione ENTER para continuar...")
        elif opcao == "2":
            testar_consistencia()
            input(f"\n{SIMBOLO_INFO} Pressione ENTER para continuar...")
        elif opcao == "3":
            print(Fore.CYAN + f"\n{SIMBOLO_INFO} Encerrando sistema...")
            print(f"{SIMBOLO_CHECK} Monitoramento finalizado com sucesso!\n")
            break
        else:
            print(Fore.RED + f"{SIMBOLO_ERRO} Opcao invalida! Tente novamente.")

# Execucao principal com menu
if __name__ == "__main__":
    # Inicializacao
    print(Fore.CYAN + """
    ***********************************************
    *                                             *
    *     SISTEMA DE MONITORAMENTO DE AGUA       *
    *                                             *
    ***********************************************
    """)

    # Executa menu interativo
    menu_principal()
