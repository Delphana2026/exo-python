while True:
    nombre = input("De quel nombre cherchez-vous le factoriel ? : ")
    try:
        nombre = int(nombre)
        break
    except ValueError:
        print("refusé")
factoriel = 1
for i in range (1,nombre + 1):
    factoriel = factoriel * i
print("le factoriel de ",nombre,"est:",factoriel)