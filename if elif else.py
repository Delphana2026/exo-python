while True:
    nombre = input("Entrez le nombre concerné")
    try:
        nombre = int(nombre)
        break
    except ValueError:
        print("refusé")
if nombre < 0:
    print(nombre,"est négatif")
elif nombre == 0:
    print(nombre,"est nul")
else:
    print(nombre,"est positif")