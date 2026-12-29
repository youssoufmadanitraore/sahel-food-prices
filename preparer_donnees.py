import glob, os
import pandas as pd

dossier = os.path.dirname(os.path.abspath(__file__))
pays = ["MLI", "BFA", "NER"]

morceaux = []
for f in glob.glob(os.path.join(dossier, "*.csv")):
    if os.path.basename(f).startswith("prix_"):
        continue  # ignore nos propres sorties
    df = pd.read_csv(f, low_memory=False)
    if "countryiso3" not in df.columns:
        continue
    df = df[df["countryiso3"].isin(pays)]
    print(f"{os.path.basename(f)} : {len(df)} lignes pour les 3 pays")
    morceaux.append(df)

if not morceaux:
    raise SystemExit("Aucun fichier utilisable trouvé.")

data = pd.concat(morceaux, ignore_index=True)
data["date"] = pd.to_datetime(data["date"], errors="coerce")
data = data.dropna(subset=["date"])
data = data[data["date"] >= "2015-01-01"]
data = data.drop_duplicates()

print("\nTotal :", len(data), "lignes")
print("Période :", data["date"].min().date(), "->", data["date"].max().date())
print(data.groupby("countryiso3").agg(
    lignes=("price", "size"),
    marches=("market", "nunique"),
    produits=("commodity", "nunique"),
    debut=("date", "min"),
    fin=("date", "max"),
))
print("\nLignes par année :")
print(data.groupby(data["date"].dt.year).size())

data.to_csv(os.path.join(dossier, "prix_sahel_2015.csv"), index=False)
print("\nprix_sahel_2015.csv créé")