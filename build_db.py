import pandas as pd
import sqlite3
df = pd.read_csv(
    "data/launch.tsv",
    sep="\t",
    skiprows=[1],
    na_values="-",
    skipinitialspace=True,
)
df = df.rename(columns={"#Launch_Tag": "Launch_Tag"})
orbital = df[df["LaunchCode"].str[0].isin(["O", "D"])]
launches = orbital[["Launch_Tag", "Launch_Date", "LV_Type", "Launch_Site", "Agency", "LaunchCode"]]
for col in launches.columns:
    launches[col] = launches[col].str.strip()
conn = sqlite3.connect("launches.db")
launches.to_sql("launches", conn, if_exists="replace", index=False)
conn.close()
print("Saved", len(launches), "launches to launches.db")