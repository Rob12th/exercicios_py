usuario = input("informe seu link ? ")
valor1 = float(input("A pontuação de estranheza do endereço/nome (de 0.0 a 5.0): "))

if valor1 > 5:
    print("Valor acima do maximo, sera substituido pelo numero 5 ")
    valor1 = 5
elif valor1 < 0 :
    print("Valor abaixo do minimo, sera substituido pelo numero 0 ")
    valor1 = 0

valor2 = float(input("E a pontuação de comportamento ou permissões incomuns (de 0.0 a 5.0): "))

if valor2 > 5:
    print("Valor acima do maximo, sera substituido pelo numero 5 ")
    valor2 = 5
elif valor2 < 0 :
    print("Valor abaixo do minimo, sera substituido pelo numero 0 ")
    valor2 = 0


nivel = valor1 + valor2 

if nivel < 3:
    print("Seguro ")
elif nivel <= 7:
    print("Risco medio, vale investigar ")
else :
    print("Alto alerta de possivel ameaça ")
