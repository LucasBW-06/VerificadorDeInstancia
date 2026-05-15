from Matching import comparar

a = input("Digite a primeira fórmula: ")
b = input("Digite a segunda fórmula: ")

is_instancia, valoracao = comparar(a, b)

if is_instancia:
    print(f"{b} é uma instância de {a}\nValoração dos átomos:")
    for base in valoracao:
        print(f"{base} := {valoracao[base]}")
else:
    print(f"{b} não é uma instância de {a}")