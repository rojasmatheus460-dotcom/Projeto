ld1 = (input("Lado do primeiro Triangulo: "))
ld2 = (input("Lado do segundo Triangulo: "))
ld3 = (input("Lado do terceiro Triangulo: "))
if ld1 == ld2 and ld2 == ld3:
    print("Triangulo Equilátero")
elif ld1 ==  ld2 or ld3 == ld1:
    print("Triangulo Isóceles")
else:
    print("Triangulo Escaleno")