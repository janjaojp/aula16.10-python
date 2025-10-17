def menu():
    print("***********************")
    print("1- somar")
    print("2- subtrair")
    print("3- multiplicar")
    print("4- dividir")
    print("***********************")
def soma(v1,v2):
    return v1+v2
def mult(v1,v2):
    return v1*v2
def sub(v1,v2):
    return v1-v2
def div(v1,v2):
    return v1/v2
v1=int(input("digite o valor do primeiro numero: "))
v2=int(input("digite o valor do segundo numero: "))
menu()
opcao=eval(input("digite a opção desejada: "))
if opcao==1:
    res=soma(v1,v2)
elif opcao==2:
    res=sub(v1,v2)
elif opcao==3:
    res=mult(v1,v2)
elif opcao==4:
    res=div(v1,v2)
else:
    print("Opção invalida.")
    exit(0)
print(f"O resultado da operação é {res}")
