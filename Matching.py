from Parser import parse
from Utility import tratamento, montador

# Função principal responsável por comparar duas fórmulas e verificar se form2 é instância de form1
def comparar(form1, form2):

    # Remove espaços e verifica erros de sintaxe
    form1 = tratamento(form1)
    form2 = tratamento(form2)

    # Verifica se a fórmula base pode caber na instância
    if not complexidade(form1, form2):
        return False

    # Converte as fórmulas em árvores sintáticas
    form1 = parse(form1)
    form2 = parse(form2)
    
    return comparador(form1, form2) # Faz a comparação estrutural

# Função usada para verificar rapidamente se a fórmula base é maior que a fórmula instanciada
def complexidade(form1, form2):

    # Conta apenas símbolos relevantes, ignorando parênteses
    if (len(form1) - form1.count("(") - form1.count(")")) > (len(form2) - form2.count("(") - form2.count(")")):
        
        return False
    
    return True

# Função recursiva que compara duas árvores sintáticas
def comparador(base, inst, valoracao={}):

    # Caso base: Se a fórmula base for uma proposição
    if base["type"] == "prop":

        # Reconstrói a fórmula da instância em texto
        instancia = montador(inst)

        # Se a variável ainda não recebeu valor, associa ela à instância encontrada
        if base["value"] not in valoracao:
            valoracao[base["value"]] = instancia

        # Se já existe uma associação, verifica se continua consistente
        elif instancia != valoracao[base["value"]]:
            return False, valoracao
        
    # Verifica se os dois nós possuem o mesmo tipo
    elif base["type"] == inst["type"]:

        # Caso especial: negação
        if base["type"] == "not":

            # Continua comparando o conteúdo negado
            return comparador(base["child"], inst["child"], valoracao)
        
        # Compara o lado esquerdo da fórmula
        continua, valoracao = comparador(base["left"], inst["left"], valoracao)

        # Se o lado esquerdo for compatível, continua no lado direito
        if continua:
            return comparador(base["right"], inst["right"], valoracao)
        else:
            return False, valoracao
        
    # Tipos diferentes -> incompatível
    else:
        return False, valoracao
    
    # Se chegou até aqui, a comparação foi válida
    return True, valoracao