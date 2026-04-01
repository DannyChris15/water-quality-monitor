import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_charts():
    """
     Loads water quality data and generates two charts:
    1. Violations bar chart for WHO standards
    2. pH distribution histogram with safe range markers"""

    # Load the dataset
    conn = sqlite3.connect('data/water_quality.db')
    df = pd.read_sql_query("SELECT * FROM water_samples", conn)
    conn.close()

    # Chart 1: WHO Standards Violations Bar Chart
    plt.figure(figsize=(10, 6))
    violation_counts = {
        'ph': ((df['ph'] < 6.5) | (df['ph'] > 8.5)).sum(),
        'Turbidity': (df['Turbidity'] > 4).sum(),
        'Sulfate': (df['Sulfate'] > 250).sum(),
        'Trihalomethanes': (df['Trihalomethanes'] > 80).sum()
    }
    sns.barplot(x=list(violation_counts.keys()), y=list(violation_counts.values()), palette='viridis')
    plt.title('WHO Standards Violations in Water Samples')
    plt.ylabel('Number of Violations')
    plt.xlabel('Parameter')
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save chart 1 instead of showing
    plt.savefig('outputs/violations_summary.png', dpi=300, bbox_inches='tight')
    print("✓ Chart 1 saved: outputs/violations_summary.png")
    
    # Clear the canvas
    plt.clf()

    # Chart 2: pH Distribution Histogram with Safe Range Markers
    plt.figure(figsize=(10, 6))
    sns.histplot(df['ph'], bins=30, kde=True, color='skyblue')
    plt.axvline(6.5, color='red', linestyle='--', label='Lower Safe Limit (6.5)')
    plt.axvline(8.5, color='green', linestyle='--', label='Upper Safe Limit (8.5)')
    plt.title('Distribution of ph Levels in Water Samples')
    plt.xlabel('ph Level')
    plt.ylabel('Frequency')
    plt.legend()
    plt.tight_layout()
    
    # Save chart 2 instead of showing
    plt.savefig('outputs/ph_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ Chart 2 saved: outputs/ph_distribution.png")
    
    # Clear the canvas
    plt.clf()