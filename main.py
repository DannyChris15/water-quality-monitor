import pandas as pd
from database import create_database
from monitor import run_monitoring
from visualize import generate_charts   

def load_and_clean_data():
    """Loads the dataset, handles missing values and returns a clean dataframe."""

    # Load the dataset
    df =pd.read_csv('data/water_potability.csv')

    # Fill missing values with column means
    df = df.fillna(df.mean())
    
    print(f"✓ Data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"✓ Missing values handled")
    
    # 3. return df
    return df



def main():
    """Main pipeline: load → store → monitor → visualize."""
    print("Starting Water Quality Monitoring Pipeline...")
    print("=" * 50)
    
    # 1. call load_and_clean_data()
    df = load_and_clean_data()

    # 2. call create_database()
    create_database(df)
    # Print confirmation message
    print("Database creation completed successfully!")

    # 3. call run_monitoring()
    run_monitoring()

    # 4. call generate_charts()
    generate_charts()
    
    print("=" * 50)
    print("Pipeline complete. Check outputs/ for charts.")

if __name__ == "__main__":
    main()
