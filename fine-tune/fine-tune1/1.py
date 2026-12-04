import pandas as pd
from scipy.stats import pearsonr

# Example DataFrame
data = {
    'Dataset_Consistency': [3.4, 4.5, 2.3, 3.8],
    'Model1_Consistency': [3.5, 4.6, 2.8, 3.7],
    'Model2_Consistency': [3.0, 4.2, 2.1, 3.9],
    'Model3_Consistency': [3.6, 4.7, 2.9, 3.6],
    'Model4_Consistency': [3.2, 4.3, 2.5, 3.5],
    # Add similar keys for Coherence, Fluency, Relevancy
}

df = pd.DataFrame(data)

# Calculate Pearson correlation for each model across each dimension
dimensions = ['Consistency', 'Coherence', 'Fluency', 'Relevancy']
models = ['Model1', 'Model2', 'Model3', 'Model4']

results = {}
for dimension in dimensions:
    results[dimension] = {}
    for model in models:
        # Assuming you have similar data organization for other dimensions
        corr, _ = pearsonr(df[f'Dataset_{dimension}'], df[f'{model}_{dimension}'])
        results[dimension][model] = corr

# Results will hold the Pearson correlation for each model across each dimension
print(results)
