# transform_clean.py

import pandas as pd
import matplotlib.pyplot as plt

RAW_FILE = "data/raw_genes.csv"
CLEAN_FILE = "data/genes_clean.csv"

# Load raw data
df = pd.read_csv(RAW_FILE)

# Create gene length column
df["gene_length"] = (df["start"] - df["end"]).abs()

# Clean missing values
df["chromosome"] = df["chromosome"].fillna("Unknown")

# Save cleaned dataset
df.to_csv(CLEAN_FILE, index=False)

print("\n=== CLEANING COMPLETE ===")
print(df.head())
print(f"\nSaved cleaned file → {CLEAN_FILE}")

# ========================
#       VISUALS
# ========================

plt.style.use("ggplot")

# 1️⃣ Histogram of gene length
plt.figure(figsize=(9,5))
plt.hist(df["gene_length"], bins=20)
plt.title("Distribution of Gene Lengths", fontsize=14)
plt.xlabel("Gene Length (bp)")
plt.ylabel("Number of Genes")
plt.tight_layout()
plt.show()

# 2️⃣ Bar chart – gene count per chromosome
chrom_counts = df["chromosome"].value_counts()

plt.figure(figsize=(9,5))
bars = chrom_counts.plot(kind="bar")

plt.title("Number of Cancer Genes per Chromosome", fontsize=14)
plt.xlabel("Chromosome")
plt.ylabel("Gene Count")

# Add value labels on top of bars
for i, v in enumerate(chrom_counts.values):
    plt.text(i, v + 0.3, str(v), ha="center")

plt.tight_layout()
plt.show()
