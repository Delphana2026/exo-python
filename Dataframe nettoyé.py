import pandas as pd

data = {
    "Nom": ["Alice", "Jean", None, "Sara", "Jean"],
    "Age": [23, None, 19, 22, None],
    "Ville": ["Paris", "Lyon", "Paris", None, "Lyon"]
}
df = pd.DataFrame(data)
print("Base originale") 
print(df) #création du dataframe sale

print(df.isnull()) #voir les données manquantes

print(df.isnull().sum()) #compter les données manquantes

df_clean = df.dropna() #supprime les lignes incomplètes
print(df_clean)

df["Age"] = df["Age"].fillna(df["Age"].mean()) #remplace les ages manquants par la moyenne
print(df)

df = df.drop_duplicates() #supprime les doublons
print(df)