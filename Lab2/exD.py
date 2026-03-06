import seaborn as sns
import matplotlib.pyplot as plt

iris = sns.load_dataset("iris")

# Pairplot
sns.pairplot(iris, hue="species", diag_kind="kde")
plt.suptitle("Pairplot Iris", y=1.02)
plt.savefig("D_pairplot.png")
plt.show()

# Violinplot
fig, axes = plt.subplots(1,4, figsize=(16,4))

cols = ["sepal_length","sepal_width","petal_length","petal_width"]

for i,col in enumerate(cols):
    sns.violinplot(data=iris, x="species", y=col, ax=axes[i])
    axes[i].set_title(col)

plt.suptitle("Distributii Iris")
plt.savefig("D_violin.png")

plt.show()