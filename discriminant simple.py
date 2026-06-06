def discriminant (a,b,c):
    delta = b**2 - 4*a*c
    return delta
a = float(input("Entrez la valeur de a :"))
b = float(input("Entrez la valeur de b :"))
c = float(input("Entrez la valeur de c :"))
print("le discriminant du polynome est:",discriminant(a,b,c))