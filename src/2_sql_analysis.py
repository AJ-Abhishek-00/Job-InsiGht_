import pandas as pd
import sqlite3
from sqlalchemy import create_engine
import os

df = pd.read_csv('data/job_postings.csv')

if os.path.exists('data/job_market.db'):
    os.remove('data/job_market.db')

engine = create_engine('sqlite:///data/job_market.db')
df.to_sql('jobs', engine, index=False, if_exists='replace')

conn = sqlite3.connect('data/job_market.db')

query = """
SELECT Job_Role, COUNT(*) AS Demand
FROM jobs
GROUP BY Job_Role
ORDER BY Demand DESC
"""

print(pd.read_sql(query, conn))

conn.close()
print("✅ SQL analysis completed")
