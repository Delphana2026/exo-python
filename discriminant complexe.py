def discriminant (a,b,c):
    d = b**2 - 4*a*c
    return d
while True:
    a = input("Entrez la valeur de a :")
    try:
        a = float(a)
        if a == 0:
            print("Il ne s'agit pas d'un polynome du second degré,a doit etre différent de 0")
        else:
            break
    except ValueError:
        print("refusé!la valeur de a doit etre un réel")
while True:
    b = input("Entrez la valeur de b :")
    try:
        b = float(b)
        break
    except ValueError:
        print("refusé")
while True:
    c = input("Entrez la valeur de c :")
    try:
        c = float(c)
        break
    except ValueError:
        print("refusé")
d = b**2 - 4*a*c
if d < 0:
    print("Le discriminant du polynome est",discriminant(a,b,c),".L'équation n'admet donc pas de solution dans R")
elif d == 0:
    print("Le discriminant du polynome est",discriminant(a,b,c),".Léquation admet donc une solution double:x = ",-b / (2*a))
else:
    print("le discriminant du polynome est:",discriminant(a,b,c),".l'équation admet donc deux solutions réelles distinctes x1 =", (-b - d**0.5) / (2*a),"et x2 =",(-b + d**0.5) / (2*a))

