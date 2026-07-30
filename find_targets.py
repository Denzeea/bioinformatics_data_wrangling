import pandas as pd
import numpy as np

np.random.seed(42)

genes = [f"GENE_{1}" for i in range (1,1001)]
log2fc = np.random.normal(0,2,1000)
p_values = np.random.uniform(0, 0.1, 1000)

raw_df = pd.DataFrame({'Gene': genes, 'log2FC': log2fc, 'p_value': p_values})
raw_df.to_csv('raw_data.csv', index=False)

print("The file with raw data was generated: raw_data.csv (1000 genes)")

data = pd.read_csv('raw_data.csv')

significant = data[(data['log2FC'] > 1) & (data['p_value'] < 0.05)]
significant = significant.sort_values(by='log2FC', ascending=False)
significant.to_csv('significant_targets.csv', index=False)

print(f"Statistically significant gene-targets found: {len(significant)}")
print("The result was sorted and saved to significant_targets.csv")

