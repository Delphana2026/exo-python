mot_de_passe = "APIAS"
mot = input("Entrez le mot de passe")
while mot != mot_de_passe:
    print("Accès refusé")
    mot = input("Entrez le mot de passe")
print("Accès autorisé")
