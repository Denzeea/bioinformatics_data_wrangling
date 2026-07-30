import pandas as pd

data = {
	'Gene_Symbol': ['MTOR', 'TP53', 'CDKN1A', 'CDKN2A', 'SIRT1'],
	'Expression_Level': [120.5, 85.2, 210.0, 195.4, 45.1],
	'Role': ['Growth', 'Tumor Suppressor', 'Senescence Marker', 'Senescence Marker', 'Anti-aging']
}

df = pd.DataFrame(data)

print("----- Initial Data RNA-seq (A piece) ------")
print(df)
print("\n")

print("--- Hight expression genes (>100) ---")
high_expression = df[df['Expression_Level'] > 100]
print(high_expression)

high_expression.to_csv('high_expression_genes.csv', index=False)
print("\n Success! Data's been saved to file high_expression_genes.csv")
