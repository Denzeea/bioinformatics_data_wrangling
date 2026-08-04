# RNA-Seq Data Wrangling Pipeline

Small Python project for cleaning and filtering RNA-seq differential expression data.

The scripts load expression tables, inspect the data and filter genes using log2 fold change and p-value thresholds.

## Tech Stack

* Python 3.10
* Pandas
* Miniconda
* Git / GitHub
* Volcano Plot

## Files

* `analyze_expression.py` - loads the dataset.
* `find_targets.py` - filters genes based on threshold values.
* `.gitignore`- excludes large raw files.

## What this project shows

* Working with tabular biological data in Pandas.
* Filtering differential expression results.
* Using a reproducible Python environment.
* Keeping the project structure simple and readable.

## Visualization

I learned how to simulate differential gene expression data and visualize it using a volcano plot.

![Volcano Plot](volcano_plot.png)
