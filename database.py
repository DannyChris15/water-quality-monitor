# Import libraries
import sqlite3
import pandas as pd

#Creating a function to create a connection to the SQLite database
def create_database(df):
    """
    Takes a dataframe and loads it into a SQLite database table called water_samples
    """

    try:
        # Create a connection to the SQLite database (or create it if it doesn't exist)
        conn = sqlite3.connect('data/water_quality.db')
        
        # Write a dataframe to a SQL table called water_samples
        df.to_sql('water_samples', conn, if_exists='replace', index = False)

        print(f"✓ Database created successfully!")
        print(f"✓ Table 'water_samples' created with {len(df)} rows")
        print(f"✓ Location: data/water_quality.db")

    except Exception as e:
        print(f"Error creating database: {e}")

    finally:
        if 'conn' in dir() and conn:
            conn.close()
        
             