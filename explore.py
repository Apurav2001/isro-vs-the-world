import pandas as pd
df = pd.read_csv("data/launch.tsv", sep="\t", skiprows=[1])
print(df.shape)