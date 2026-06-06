while True:
    année = input("Entrez l'année concernée: ")
    try:
        année = int(année)
        break
    except ValueError:
        print("Pas de chaines de caractère")
def calendrier1(mois):
    for i in range(1,32):
        print(i,mois,année)
def calendrier2(mois):
    for i in range(1,31):
        print(i,mois,année)
def calendrier3(mois):
    for i in range(1,30):
        print(i,mois,année)
mois = ["janvier","février","mars","avril","mai","juin","juillet","aout","septembre","octobre","novembre","décembre"]
calendrier1(mois[-12])
calendrier3(mois[-11])
calendrier1(mois[-10])
calendrier2(mois[-9])
calendrier1(mois[-8])
calendrier2(mois[-7])
calendrier1(mois[-6])
calendrier1(mois[-5])
calendrier2(mois[-4])
calendrier1(mois[-3])
calendrier2(mois[-2])
calendrier1(mois[-1])


