from Parser import parse
from Utility import tratamento, montador

def comparar(form1, form2):
    form1 = tratamento(form1)
    form2 = tratamento(form2)

    if not complexidade(form1, form2):
        return False

    form1 = parse(form1)
    form2 = parse(form2)

    return comparador(form1, form2)

def complexidade(form1, form2):
    if (len(form1) - form1.count("(") - form1.count(")")) > (len(form2) - form2.count("(") - form2.count(")")):
        return False
    return True

def comparador(base, inst, valoracao={}):
    if base["type"] == "prop":
        instancia = montador(inst)

        if base["value"] not in valoracao:
            valoracao[base["value"]] = instancia

        elif instancia != valoracao[base["value"]]:
            return False, valoracao
        
    elif base["type"] == inst["type"]:
        if base["type"] == "not":
            return comparador(base["child"], inst["child"], valoracao)
        continua, valoracao = comparador(base["left"], inst["left"], valoracao)
        if continua:
            return comparador(base["right"], inst["right"], valoracao)
        else:
            return False, valoracao
    else:
        return False, valoracao
    
    return True, valoracao