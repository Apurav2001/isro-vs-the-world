import pandas as pd
df = pd.read_csv(
    "data/launch.tsv",
    sep="\t",
    skiprows=[1],
    na_values="-",
    skipinitialspace=True,
)
df = df.rename(columns={"#Launch_Tag": "Launch_Tag"})
orbital = df[df["LaunchCode"].str[0].isin(["O", "D"])]
orbital["Year"] = orbital["Launch_Date"].str[:4].astype(int)
orbital["Decade"] = (orbital["Year"] // 10) * 10
india = orbital[orbital["Agency"].isin(["ISRO", "ISRO/NSIL", "NSIL"])]
print(len(india))
print(india["LaunchCode"].str[1].value_counts())
print(orbital["LaunchCode"].str[1].value_counts(normalize=True))
spacex = orbital[orbital["Agency"] == "SPX"]
print(spacex["LaunchCode"].str[1].value_counts(normalize=True))
print(pd.crosstab(india["Decade"], india["LaunchCode"].str[1]))