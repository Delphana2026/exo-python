while True:
    carré = input("De quel nombre cherchez-vous le carré?: ")
    try:
        carré = int(carré)
        break
    except ValueError:
        print("refusé")
print(carré,"*",carré,"=",carré * carré)

