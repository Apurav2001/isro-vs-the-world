import sqlite3
import pandas as pd
conn = sqlite3.connect("launches.db")
query = """
SELECT SUBSTR(Launch_Date, 1, 3) || '0' AS decade,
       COUNT(*) AS launches,
       SUM(SUBSTR(LaunchCode, 2, 1) = 'S') AS successes,
       ROUND(100.0 * SUM(SUBSTR(LaunchCode, 2, 1) = 'S') / COUNT(*), 1) AS success_rate
FROM launches
WHERE Agency IN ('ISRO', 'ISRO/NSIL', 'NSIL')
GROUP BY decade
ORDER BY decade
"""
print(pd.read_sql_query(query, conn))