import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("internship.db")

# JOIN query
query = """
SELECT 
    interns.name AS intern_name,
    interns.track,
    interns.stipend,
    mentors.mentor_name
FROM interns
INNER JOIN mentors
ON interns.track = mentors.track;
"""

# Load into Pandas DataFrame
df = pd.read_sql_query(query, conn)

# Print result
print(df)

# Close connection
conn.close()
