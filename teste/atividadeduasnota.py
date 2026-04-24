nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1 + nota2) /2
if media >=7:
    print(f"APROVADO - MÉDIA:{media}")
elif media < 7:
    print(f"REPROVADO - MÉDIA:{media} ")
elif media == 10:
    print(f"APROVADO COM DISTINÇÃO - MÉDIA:{media} ")