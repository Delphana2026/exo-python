while True:
    nombre = input("De quel nombre voulez-vous la table de multiplication ?")
    try:
        nombre = int(nombre)
        break
    except ValueError:
        print("refusé")
print("Table de multiplication de ",nombre)
for i in range (0,13):
    print(nombre,"*",i,"=",nombre*i)