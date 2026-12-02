import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("base_prospect.csv", encoding="latin-1", dtype={"code_cr": "string", "dept": "string"})

print(df.shape) # affiche le nombre de lignes puis le nombre de colonnes
print(df[["code_cr", "dept", "effectif"]].head()) # affiche les 5 premières lignes de trois colonnes.
print(df.dtypes) # affiche le type utilisé par pandas pour chaque colonne
print(df.isna().sum()) # repère les valeurs manquantes reconnues par pandas, puis les compte colonne par colonne.

print("")
print("------------------------------------------------------------------------------------------------")
print("")

for nom in df.columns:
    valeurs = df[nom].dropna().unique() # sélectionne la colonne, Sans les valeurs manquantes, puis récupère une seule fois chaque valeur présente.
    print(nom, "|", len(valeurs), "valeurs distinctes | exemples", valeurs[:5].tolist())

export_depasse_total = df["ca_export_FK"] > df["ca_total_FL"]
print("Lignes où le CA export dépasse le CA total", export_depasse_total.sum())
print("Lignes dans la classe de risque 1-6", (df["risque"] == "1-6").sum())

print("")
print("------------------------------------------------------------------------------------------------")
print("")

# Distribution des variables

# 1/18 code_cr

code_cr = df["code_cr"]
effectifs_cr = code_cr.value_counts()
print(effectifs_cr)
print("Mode", code_cr.mode().tolist())
print("Valeurs manquantes", code_cr.isna().sum())

effectifs_cr.plot.bar(rot=0)
plt.title("Nombre de prospects par caisse régionale")
plt.xlabel("Code de la caisse")
plt.ylabel("Nombre de prospects")
plt.savefig("barres_code_cr.png", dpi=150, bbox_inches="tight")
plt.close()