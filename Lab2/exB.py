import pandas as pd
import seaborn as sns

tips = sns.load_dataset("tips")

# 1. Dimensiune + tipuri + statistici
print("Dimensiune:", tips.shape)
print("\nTipuri de date:")
print(tips.dtypes)

print("\nStatistici:")
print(tips.describe())

# 2. Bacsis mediu per zi si sex
print("\nBacsis mediu per zi si sex:")
print(tips.groupby(["day", "sex"]).mean(numeric_only=True)["tip"])

# 3. procent_bacsis
tips_copy = tips.copy()

tips_copy["procent_bacsis"] = (tips_copy["tip"] / tips_copy["total_bill"]) * 100

print("\nPrimele valori:")
print(tips_copy.head())

# 4. Top 5 cele mai generoase mese
top5 = tips_copy.sort_values("procent_bacsis", ascending=False).head(5)

print("\nTop 5 bacsisuri:")
print(top5)

# 5. Numar mese per zi si fumatori
print("\nNumar mese per zi si fumatori:")
print(tips.groupby(["day", "smoker"]).size())