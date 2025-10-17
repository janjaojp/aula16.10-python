def calcular_fatorial(n):
    if n<0:
        return None # não existe fatorial de numero negativo
    resultado=1
    for i in range(1,n+1):
        resultado*=i
    return resultado
while True:
    try:
        numero=int(input("digite um numero positivo(ou -1 para sair): "))
        if numero==-1:
            print("encerrando o programa. até logo!")
            break #sai do loop
        elif numero<0:
            print("erro: o numero deve ser positivo!")
            continue #volta para o inicio do loop
        else:
            fatorial=calcular_fatorial(numero)
            print(f"o fatorial de {numero} é {fatorial}!")
    except ValueError:
            prin("entrada invalida! por favor, digite um numero inteiro.")
