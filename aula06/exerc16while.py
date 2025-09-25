numero = 1000
contador = 0
while numero <= 2000:
    if (numero % 11) == 5:
        print (f"O valor é {numero}")
        contador += 1
    numero += 1

print(f" No while {contador} numeros")
