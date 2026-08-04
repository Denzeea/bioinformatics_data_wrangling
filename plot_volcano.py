import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

file_name = 'results.csv'

if os.path.exists(file_name):
	df = pd.read_csv(file_name)
else:
	np.random.seed(45)
	df = pd.DataFrame({
		'gene': ['Gene_' + str(i) for i in range(1500)],
		'log2FC': np.random.normal(0, 2.5, 1500),
		'p_value': np.random.uniform(0.00001, 1, 1500)
	})

df['-log10(p_value)'] = -np.log10(df['p_value'])

df['Significance'] = 'Not significant'

df.loc[(df['p_value'] < 0.05) & (df['log2FC'] > 1), 'Significance'] = 'Overexpressed'
df.loc[(df['p_value'] < 0.05) & (df['log2FC'] < -1), 'Significance'] = 'Knockdown'

plt.figure(figsize=(10, 8))
sns.set_theme(style="whitegrid")

palette = {
	'Not significant': 'lightgrey',
	'Overexpressed': '#d62728',
	'Knockdown': '#1f77b4'
}

sns.scatterplot(
	data=df,
	x='log2FC',
	y='-log10(p_value)',
	hue='Significance',
	palette=palette,
	alpha=0.7,
	s=30
)

plt.axhline(y=-np.log10(0.05), color='black', linestyle='--', alpha=0.5, label='p-value = 0.05')
plt.axvline(x=1, color='black', linestyle='--', alpha=0.5, label='log2FC = 1')
plt.axvline(x=-1, color='black', linestyle='--', alpha=0.5)

plt.title('Volcano Plot: Differential gene expression emulation', fontsize=16, pad=15)
plt.xlabel('log2 FoldChange', fontsize=14)
plt.ylabel('-log10 (p-value)', fontsize=14)

plt.tight_layout()
plt.savefig('volcano_plot.png', dpi=300)
