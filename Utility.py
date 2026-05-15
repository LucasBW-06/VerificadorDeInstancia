from erros import ErroDeSintaxe

def tratamento(formula):
    formula = formula.replace(" ", "")
    verifica_erro(formula)
    return formula

def verifica_erro(formula):
    conectivos = {">", "&", "|"}
    negacao = "~"

    pilha = 0
    n = len(formula)

    for i, c in enumerate(formula):
        prox = formula[i+1] if i+1 < n else None

        if c not in conectivos and c not in "()~":
            if prox == '(':
                raise ErroDeSintaxe(formula)

            if prox == negacao:
                raise ErroDeSintaxe(formula)

        if c == ')' and prox == negacao:
            raise ErroDeSintaxe(formula)

        if c == negacao and prox == ')':
            raise ErroDeSintaxe(formula)

        if c == negacao and prox in conectivos:
            raise ErroDeSintaxe(formula)

        if c == negacao and prox is None:
            raise ErroDeSintaxe(formula)

        if c == ')':
            pilha -= 1

            if pilha < 0:
                raise ErroDeSintaxe(formula)

            if prox and prox not in conectivos and prox not in ["(", ")"]:
                raise ErroDeSintaxe(formula)

        if c == '(' and prox == ')':
            raise ErroDeSintaxe(formula)

        if c == '(' and prox in conectivos:
            raise ErroDeSintaxe(formula)

        if c in conectivos and prox == ')':
            raise ErroDeSintaxe(formula)

        if c in conectivos and prox in conectivos:
            raise ErroDeSintaxe(formula)

        if c == '(':
            pilha += 1

    if pilha > 0:
        raise ErroDeSintaxe(formula)

    if formula[-1] in conectivos:
        raise ErroDeSintaxe(formula)
    
def montador(formula):

    if formula["type"] == "prop":
        return formula["value"]

    elif formula["type"] == "not":
        child = montador(formula["child"])

        if formula["child"]["type"] != "prop":
            child = f"({child})"

        return "~" + child

    op = {
        "conditional": ">",
        "and": "&",
        "or": "|"
    }

    left = montador(formula["left"])
    right = montador(formula["right"])

    if formula["left"]["type"] not in ["prop", "not"]:
        left = f"({left})"

    if formula["right"]["type"] not in ["prop", "not"]:
        right = f"({right})"

    return left + op[formula["type"]] + right