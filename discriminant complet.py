def discriminant (a,b,c):
    d = b**2 - 4*a*c
    return d
a = float(input("Entrez la valeur de a :"))
if a == 0:
    print("Il ne s'agit pas d'un polynome du second degré,a doit etre différent de 0")
else:
    b = float(input("Entrez la valeur de b :"))
    c = float(input("Entrez la valeur de c :"))
    d = b**2 - 4*a*c
    if d < 0:
        print("Le discriminant du polynome est",discriminant(a,b,c),".L'équation n'admet donc pas de solution dans R")
    elif d == 0:
        print("Le discriminant du polynome est",discriminant(a,b,c),".Léquation admet donc une solution double:x = ",-b / (2*a))
    else:
        print("le discriminant du polynome est:",discriminant(a,b,c),".l'équation admet donc deux solutions réelles distinctes x1 =", (-b - d**0.5) / (2*a),"et x2 =",(-b + d**0.5) / (2*a))
