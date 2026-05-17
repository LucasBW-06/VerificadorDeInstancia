'''O parser recebe uma fórmula em linguagem escrita e retorna em árvore sintática'''

# Recebe uma fórmula em string e retorna sua estrutura em árvore
def parse(formula):
    f, _ = parser_parens(formula) # Primeiro separa os parênteses em listas aninhadas
    return estruturar(f) # Depois converte essa estrutura em árvore lógica

# Função responsável por interpretar os parênteses e transformar a fórmula em listas aninhadas
def parser_parens(formula, i=0):
    resultado = [] # Lista que armazenará os elementos encontrados
    texto = "" # Texto temporário acumulado

    # Função interna usada para transformar o texto acumulado em tokens
    def desempacotar():
        nonlocal texto, resultado

        # Só executa se houver texto acumulado
        if texto:
            # Converte o texto em tokens e adiciona ao resultado
            resultado.extend(tokenizar(texto))

            texto = "" # Limpa o texto acumulado

    # Percorre a fórmula caractere por caractere
    while i < len(formula):
        c = formula[i]

        # Encontrou abertura de parêntese
        if c == "(":
            desempacotar() # Processa o texto acumulado antes do parêntese

            # Chama recursivamente para processar o conteúdo interno
            sub, i = parser_parens(formula, i + 1)

            # Adiciona a sublista encontrada
            resultado.append(sub)

        # Encontrou fechamento de parêntese
        elif c == ")":
            desempacotar() # Processa texto pendente

            # Retorna o resultado atual e posição do índice
            return resultado, i

        else:
            
            # Acumula caracteres normais
            texto += c

        i += 1

    desempacotar() # Processa qualquer texto restante

    return resultado, i

# Função responsável por dividir a fórmula em tokens
# Exemplo: "P&Q" vira ["P", "&", "Q"]
def tokenizar(formula):
    
    # Conectivos válidos
    conectivos = {"&", "|", ">", "~"}

    tokens = [] # Lista final de tokens
    texto = "" # Texto temporário acumulado

    # Percorre cada caractere
    for c in formula:
        
        # Se encontrar conectivo
        if c in conectivos:
            
            # Adiciona proposição acumulada antes do conectivo
            if texto:
                tokens.append(texto)
                texto = ""

            # Adiciona o conectivo como token separado
            tokens.append(c)

        else:
            # Continua acumulando texto
            texto += c

    # Adiciona o último texto acumulado
    if texto:
        tokens.append(texto)

    return tokens

# Função que transforma listas/tokens em uma árvore sintática lógica
def estruturar(formula): 
    
    # Caso base: Se for string, é uma proposição simples
    if isinstance(formula, str):
        return {
            "type": "prop",
            "value": formula
        }

    # Se for lista, precisamos interpretar operadores
    if isinstance(formula, list):

        # Remove listas desnecessárias. Exemplo: [["P"]] vira "P"
        if len(formula) == 1:
            return estruturar(formula[0])

        # Ordem de precedência dos operadores: conditional > or > and
        for op, tipo in [
            (">", "conditional"),
            ("|", "or"),
            ("&", "and")
        ]:

            # Percorre da direita para esquerda
            for i in range(len(formula) - 1, -1, -1):

                # Encontrou operador correspondente
                if formula[i] == op:
                    return {
                        "type": tipo,

                        # Parte esquerda da expressão
                        "left": estruturar(formula[:i]),

                        # Parte direita da expressão
                        "right": estruturar(formula[i + 1:])
                    }


        # Caso de negação. Exemplo: ["~", "P"]
        if formula[0] == "~":
            return {
                "type": "not",

                # Elemento negado
                "child": estruturar(formula[1:])
            }