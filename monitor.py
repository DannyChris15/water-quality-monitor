# Import libraries
import sqlite3
import pandas as pd

def run_monitoring():
    """
     Connects to the water quality database and runs monitoring queries
    """

    conn = sqlite3.connect("data/water_quality.db")

    try:
        # Query 1: Count total number of samples
        query1 = "SELECT COUNT(*) AS total_samples FROM water_samples"
        total_samples = pd.read_sql_query(query1, conn)
        
        print("=" * 50)
        print("MONITORING REPORT")
        print("=" * 50)
        print("\nQuery 1: Total Number of Samples")
        print("-" * 30)
        print(f"Total samples: {total_samples['total_samples'][0]}")

        # Query 2: Find all samples where pH is outside the safe range (6.5 - 8.5)
        query2 = """ SELECT * FROM water_samples
                     WHERE pH < 6.5 OR pH > 8.5 """
        unsafe_ph = pd.read_sql_query(query2,conn)

        print("\nQuery 2: Samples with pH Outside Safe Range (6.5 - 8.5)")
        print("-" * 50)
        if len(unsafe_ph) > 0:
            print(unsafe_ph.to_string(index=False))
            print(f"\nTotal unsafe pH samples: {len(unsafe_ph)}")
        else:
            print("All samples have pH within the safe range.")

        # Query 3: Find all samples where Turbidity exceeds 4 NTU
        query3 = """ SELECT * FROM water_samples
                     WHERE Turbidity > 4 """
        high_turbidity = pd.read_sql_query(query3,conn)
        print("\nQuery 3: Samples with High Turbidity (> 4 NTU)")
        print("-" * 50)
        if len(high_turbidity) > 0:
            print(high_turbidity.to_string(index=False))
            print(f"\nTotal high turbidity samples: {len(high_turbidity)}")
        else:
            print("All samples have Turbidity within the safe range.")

        # Query 4 — Sulfate violations (Sulfate > 250)
        query4 = """ SELECT * FROM water_samples
                     WHERE Sulfate > 250 """
        high_sulfate = pd.read_sql_query(query4,conn)
        print("\nQuery 4: Samples with High Sulfate (> 250 mg/L)")
        print("-" * 50)
        if len(high_sulfate) > 0:
            print(high_sulfate.to_string(index=False))
            print(f"\nTotal high sulfate samples: {len(high_sulfate)}")
        else:
            print("All samples have Sulfate within the safe range.")

        # Query 5 — Trihalomethanes violations (Trihalomethanes > 80)
        query5 = """ SELECT * FROM water_samples
                     WHERE Trihalomethanes > 80 """
        high_thm = pd.read_sql_query(query5,conn)
        print("\nQuery 5: Samples with High Trihalomethanes (> 80 µg/L)")
        print("-" * 50)
        if len(high_thm) > 0:
            print(high_thm.to_string(index=False))
            print(f"\nTotal high trihalomethanes samples: {len(high_thm)}")
        else:
            print("All samples have Trihalomethanes within the safe range.")


         # Print summary
        print("\n" + "=" * 50)
        print("MONITORING SUMMARY")
        print("=" * 50)
        print(f"Total samples analyzed: {total_samples['total_samples'][0]}")
        print(f"Samples with unsafe pH: {len(unsafe_ph)}")
        print(f"Samples with high turbidity: {len(high_turbidity)}")
        print(f"Samples with high sulfate: {len(high_sulfate)}")
        print(f"Samples with high trihalomethanes: {len(high_thm)}")

    except Exception as e:
        print(f"An error occurred: {e}")    

    finally:
        conn.close()    