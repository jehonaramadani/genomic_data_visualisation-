import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load gene data
df = pd.read_csv("data/genes.csv")
print("Data loaded! Quick look:")
print(df.head())

#check missing values
print("\nMissing values per column:\n", df.isnull().sum())

# Make a folder for plots if it doesn't exist
if not os.path.exists("results"):
    os.makedirs("results")

#Gene count per chromosome
chrom_counts = df["chromosome"].value_counts().sort_index()
print("Chromosome counts:\n", chrom_counts)

plt.figure(figsize=(10, 4))  
sns.barplot(x=chrom_counts.index, y=chrom_counts.values, color="skyblue")
plt.title("Gene count by chromosome")
plt.xlabel("Chromosome")
plt.ylabel("Number of genes")
plt.savefig("results/chromosome_counts.png")
plt.show()

#Distribution of expression levels
plt.figure(figsize=(9, 6))
sns.histplot(df["expression_level"], bins=12, color="mediumseagreen")  
plt.title("Distribution of gene expression")
plt.xlabel("Expression level")
plt.ylabel("Frequency")
plt.show()
plt.savefig("results/expression_hist.png") 

#highly expressed genes
top_genes = df.sort_values("expression_level", ascending=False).head(5)
print("Top 5 highly expressed genes:\n", top_genes[["gene_name", "expression_level"]])

plt.figure(figsize=(10, 6))
sns.barplot(x="gene_name", y="expression_level", data=top_genes)
plt.xticks(rotation=30)  
plt.title("Top 5 Genes by Expression")
plt.xlabel("Gene")
plt.ylabel("Expression Level")
plt.show()
plt.savefig("results/top_genes.png")

print("Done! Plots in the 'results/' folder.")