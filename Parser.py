def parse(formula):
    f, _ = parser_parens(formula)
    return estruturar(f)

def parser_parens(formula, i=0):
    resultado = []
    texto = ""

    def desempacotar():
        nonlocal texto, resultado
        if texto:
            resultado.extend(tokenizar(texto))
            texto = ""

    while i < len(formula):
        c = formula[i]

        if c == "(":
            desempacotar()
            sub, i = parser_parens(formula, i + 1)
            resultado.append(sub)

        elif c == ")":
            desempacotar()
            return resultado, i

        else:
            texto += c

        i += 1

    desempacotar()
    return resultado, i

def tokenizar(formula):
    conectivos = {"&", "|", ">", "~"}

    tokens = []
    texto = ""

    for c in formula:
        if c in conectivos:
            if texto:
                tokens.append(texto)
                texto = ""

            tokens.append(c)

        else:
            texto += c

    if texto:
        tokens.append(texto)

    return tokens

def estruturar(formula): 
    if isinstance(formula, str):
        return {
            "type": "prop",
            "value": formula
        }

    if isinstance(formula, list):

        if len(formula) == 1:
            return estruturar(formula[0])

        for op, tipo in [
            (">", "conditional"),
            ("|", "or"),
            ("&", "and")
        ]:

            for i in range(len(formula) - 1, -1, -1):

                if formula[i] == op:
                    return {
                        "type": tipo,
                        "left": estruturar(formula[:i]),
                        "right": estruturar(formula[i + 1:])
                    }

        if formula[0] == "~":
            return {
                "type": "not",
                "child": estruturar(formula[1:])
            }