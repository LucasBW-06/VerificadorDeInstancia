from erros import ErroDeSintaxe
'''Funções de utilidade agrupadas num arquivo'''

# Remove espaços da fórmula e verifica se há erros de sintaxe
def tratamento(formula):
    formula = formula.replace(" ", "") # Remove todos os espaços em branco
    verifica_erro(formula) # Chama a função que valida a fórmula
    return formula

# Função responsável por verificar erros de sintaxe na fórmula lógica
def verifica_erro(formula):
    
    conectivos = {">", "&", "|"} # Conjunto de conectivos binários válidos
    negacao = "~" # Símbolo de negação

    pilha = 0 # Variável usada para controlar os parênteses
    n = len(formula) # Tamanho da fórmula

    # Percorre cada caractere da fórmula
    for i, c in enumerate(formula):

        # Próximo caractere da fórmula (ou None se estiver no final)
        prox = formula[i+1] if i+1 < n else None

        # Verifica proposições (caracteres que não são conectivos nem símbolos especiais)
        if c not in conectivos and c not in "()~":

            # Exemplo inválido: P(
            if prox == '(':
                raise ErroDeSintaxe(formula)

            # Exemplo inválido: P~
            if prox == negacao:
                raise ErroDeSintaxe(formula)

        # Exemplo inválido: )~
        if c == ')' and prox == negacao:
            raise ErroDeSintaxe(formula)
        
        # Exemplo inválido: ~)
        if c == negacao and prox == ')':
            raise ErroDeSintaxe(formula)

        # Exemplo inválido: ~&
        if c == negacao and prox in conectivos:
            raise ErroDeSintaxe(formula)

        # Exemplo inválido: fórmula terminando com ~
        if c == negacao and prox is None:
            raise ErroDeSintaxe(formula)

        # Tratamento de fechamento de parênteses
        if c == ')':
            pilha -= 1 # Remove um nível da pilha

            # Se pilha ficar negativa, há parêntese fechando sem abrir
            if pilha < 0:
                raise ErroDeSintaxe(formula)

            # Exemplo inválido: )P
            if prox and prox not in conectivos and prox not in ["(", ")"]:
                raise ErroDeSintaxe(formula)

        # Exemplo inválido: ()
        if c == '(' and prox == ')':
            raise ErroDeSintaxe(formula)

        # Exemplo inválido: (&
        if c == '(' and prox in conectivos:
            raise ErroDeSintaxe(formula)

        # Exemplo inválido: &)
        if c in conectivos and prox == ')':
            raise ErroDeSintaxe(formula)

        # Exemplo inválido: &&
        if c in conectivos and prox in conectivos:
            raise ErroDeSintaxe(formula)

        # Tratamento de abertura de parênteses
        if c == '(':
            pilha += 1

    # Se ainda houver parênteses abertos
    if pilha > 0:
        raise ErroDeSintaxe(formula)

    # Fórmula não pode terminar com conectivo
    if formula[-1] in conectivos:
        raise ErroDeSintaxe(formula)

# Função responsável por reconstruir a fórmula a partir da árvore sintática    
def montador(formula):

    # Caso base: proposição simples
    if formula["type"] == "prop":
        return formula["value"]

    # Caso de negação
    elif formula["type"] == "not":

        # Monta o conteúdo interno
        child = montador(formula["child"])

        # Se o filho não for proposição simples, adiciona parênteses
        if formula["child"]["type"] != "prop":
            child = f"({child})"

        # Retorna fórmula negada
        return "~" + child

    # Dicionário que converte tipos em símbolos
    op = {
        "conditional": ">",
        "and": "&",
        "or": "|"
    }

    # Monta lado esquerdo e direito da fórmula
    left = montador(formula["left"])
    right = montador(formula["right"])

    # Adiciona parênteses quando necessário
    if formula["left"]["type"] not in ["prop", "not"]:
        left = f"({left})"

    if formula["right"]["type"] not in ["prop", "not"]:
        right = f"({right})"

    # Retorna fórmula final montada
    return left + op[formula["type"]] + right