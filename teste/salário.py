salario = int(input("Digite o Salário: "))
reajuste = salario * 15/100
reajuste2 = salario * 10/100
reajuste3 = salario * 5/100
if salario <= 500:
    print("Salario depois do reajuste: "), print(salario + reajuste)
elif salario <= 1000:
    print("Salário depois do reajuste: "), print(salario + reajuste2)
elif salario > 1000:
    print("Salário depois do reajuste: "), print(salario + reajuste3)