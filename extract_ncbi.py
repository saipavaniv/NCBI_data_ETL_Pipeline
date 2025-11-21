# extract_ncbi.py

import json
import pandas as pd
from Bio import Entrez
from config import NCBI_API_KEY, NCBI_EMAIL


def fetch_gene(symbol):
    try:
        # Search for gene ID
        handle = Entrez.esearch(db="gene", term=f"{symbol}[sym]")
        result = Entrez.read(handle)

        if not result["IdList"]:
            return None

        gene_id = result["IdList"][0]

        # Fetch metadata
        handle = Entrez.esummary(db="gene", id=gene_id, retmode="json")
        summary = json.loads(handle.read())["result"][gene_id]

        return {
            "gene_id": gene_id,
            "symbol": symbol,
            "chromosome": summary.get("chromosome"),
            "start": summary.get("genomicinfo", [{}])[0].get("chrstart"),
            "end": summary.get("genomicinfo", [{}])[0].get("chrstop"),
            "summary": summary.get("summary"),
        }

    except Exception as e:
        print("Error for", symbol, "→", e)
        return None


if __name__ == "__main__":
    # Load gene list
    with open("data/gene_list.txt") as f:
        genes = [line.strip() for line in f.readlines()]

    records = []
    for g in genes:
        print("Fetching:", g)
        info = fetch_gene(g)
        if info:
            records.append(info)

    df = pd.DataFrame(records)
    df.to_csv("data/raw_genes.csv", index=False)
    print("\nSaved → data/raw_genes.csv")
