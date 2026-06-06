def moyenne (m,p,s,f,a,h,i,e):
    moyenne = (m*6 + p*5 + s*2 + f*2 + a*2 + h*2 + i*2 + e*1)/22
    return moyenne
while True:
    m = input("Entrez votre moyenne en mathématique: ")
    try:
        m = float(m)
        break
    except ValueError: 
        print("Refusé!")
while True:
    p = input("Entrez votre moyenne en PCT: ")
    try:
        p = float(p)
        break
    except ValueError:
        print("Refusé!")
while True:
    s = input("Entrez votre moyenne en SVT: ")
    try:
        s = float(s)
        break
    except ValueError:
        print("Refusé!")
while True:
    f = input("Entrez votre moyenne en français: ")
    try:
        f = float(f)
        break
    except ValueError:
        print("Refusé!")
while True:
    a = input("Entrez votre moyenne en anglais: ")
    try:
        a = float(a)
        break
    except ValueError:
        print("Refusé!")
while True:
    h = input("Entrez votre moyenne en histoire-géographie: ")
    try:
        h = float(h)
        break
    except ValueError:
        print("Refusé!")
while True:
    i = input("Entrez votre moyenne en philosophie: ")
    try:
        i = float(i)
        break
    except ValueError:
        print("Refusé!")
while True:
    e = input("Entrez votre moyenne en EPS: ")
    try:
        e = float(e)
        break
    except ValueError:
        print("Refusé!")
print("Vous avez totalisé une moyenne de",moyenne(m,p,s,f,a,h,i,e))
