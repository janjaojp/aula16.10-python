def calcular_imc(peso,altura):
    return peso/(altura**2)
def classificar_imc(imc):
    if imc<18.5:
        return "abaixo do peso"
    elif imc<24.9:
        return "peso normal"
    elif imc<29.9:
        return "acima do peso"
    elif imc<34.9:
        return "obesidade grau I"
    elif imc<39.9:
        return "obesidade grau II"
    else:
        return "obesidade grau III(morbida)"
while True:
    try:
        print("\n===Calculo do IMC===")
        print("digite -1 no peso para encerrar o programa")
        peso=float(input("informe seu peso(kg): "))
        if peso==-1:
            print("encerrando o programa. até logo.")
            break
        altura=float(input("informe sua altura(m): "))
        if peso<=0 or altura<=0:
            print("erro: valores de peso e alturas devem ser positivos!")
            continue
        imc=calcular_imc(peso,altura)
        situacao=classificar_imc(imc)
        print(f"\nSeu IMC é {imc:.2f}")
        print(f"situação: {situacao}")
    except ValueError:
        print("entrada invalida! por favor, digte valores numericos.")
        
