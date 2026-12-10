
aluno = input("qual seu nome? ")
nota1 = int(input("escreva sua nota 1:  "))
nota2 = int(input("escreva sua nota 2:  "))
nota3 = int(input("escreva sua nota 3:  "))
media = (nota1 + nota2 + nota3) / 3

if media < 5:
    print("Reprovado ")
elif media <= 6:
    print("Aprovado")
else:
    print("Nota Perfeita")
