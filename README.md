# Water Quality Monitor
### An Automated Environmental Monitoring Pipeline Using Python and SQL

---

## Overview

Access to safe drinking water is one of the most critical public health challenges of our time. This project builds an automated data pipeline that loads real-world water quality measurements, stores them in a structured database, and systematically evaluates each sample against **WHO (World Health Organization) drinking water safety standards**.

The analysis revealed that the majority of water samples in this dataset fail to meet international safety thresholds — with **98% of samples exceeding safe sulfate limits** and **44% recording unsafe pH levels** — findings that underscore the urgent need for scalable, automated water quality monitoring systems in environmental public health practice.

---

## The Problem This Solves

Traditional water quality monitoring is often manual, slow, and inconsistent. A data analyst or public health officer reviewing thousands of water samples by hand is prone to error and unable to detect patterns at scale.

This project demonstrates how a lightweight automated pipeline can:
- Flag violations across multiple parameters simultaneously
- Produce consistent, reproducible monitoring reports
- Visualize distributions and safety thresholds for rapid interpretation
- Scale to any dataset with minimal modification

---

## Tools Used

| Tool | Purpose |
|---|---|
| **Python** | Core programming language for the pipeline |
| **Pandas** | Data loading, cleaning, and mean imputation for missing values |
| **SQLite** | Lightweight database to store and query water samples |
| **SQL** | Querying the database against WHO safety thresholds |
| **Matplotlib** | Generating charts and saving visualizations |
| **Seaborn** | Styling charts for clear, readable output |

---

## Project Structure

```
water-quality-monitor/
│
├── data/
│   ├── water_potability.csv       ← Raw dataset (from Kaggle)
│   └── water_quality.db           ← SQLite database (auto-generated)
│
├── outputs/
│   ├── violations_summary.png     ← Bar chart of WHO violations
│   └── ph_distribution.png        ← pH distribution histogram
│
├── main.py                        ← Entry point — runs the full pipeline
├── database.py                    ← Creates and populates the SQLite database
├── monitor.py                     ← SQL queries to detect WHO violations
├── visualize.py                   ← Generates and saves charts
├── requirements.txt               ← Python dependencies
└── README.md                      ← Project documentation
```

---

## How To Run

**1. Clone the repository**
```bash
git clone https://github.com/DannyChris15/water-quality-monitor.git
cd water-quality-monitor
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Download the dataset**

Go to [kaggle.com/datasets/adityakadiwal/water-potability](https://www.kaggle.com/datasets/adityakadiwal/water-potability), download `water_potability.csv` and place it in the `data/` folder.

**5. Run the pipeline**
```bash
python main.py
```

The pipeline will automatically:
- Load and clean the dataset
- Create the SQLite database
- Run all WHO compliance queries
- Save charts to the `outputs/` folder

---

## Key Findings

Analysis was conducted on **3,276 water samples** evaluated against WHO drinking water safety standards. The results are as follows:

| Parameter | WHO Safe Limit | Violations Found | Violation Rate |
|---|---|---|---|
| pH | 6.5 – 8.5 | 1,457 samples | 44.5% |
| Turbidity | < 4 NTU | 1,570 samples | 47.9% |
| Sulfate | < 250 mg/L | 3,218 samples | 98.2% |
| Trihalomethanes | < 80 µg/L | 602 samples | 18.4% |

The sulfate finding is particularly significant — **98.2% of samples exceed the WHO recommended limit**, suggesting either a systematic data quality issue or a population of water sources with critically elevated mineral concentrations. Both interpretations have important implications for public health intervention.

---

## Methodology Note

**Missing Data:** Three columns contained missing values — pH (491), Sulfate (781), and Trihalomethanes (162) — totalling 1,434 missing entries. These were handled using **mean imputation** (replacing missing values with the column average) to preserve dataset size while maintaining statistical integrity. Dropping affected rows would have removed approximately 44% of the dataset.

---

## Data Source

**Dataset:** Water Potability Dataset  
**Source:** Kaggle — [adityakadiwal/water-potability](https://www.kaggle.com/datasets/adityakadiwal/water-potability)  
**Records:** 3,276 water samples  
**Features:** 10 physicochemical parameters including pH, Hardness, Solids, Chloramines, Sulfate, Conductivity, Organic Carbon, Trihalomethanes, and Turbidity

---

## Author

**Daniel Christian Anane-Boadaa**  
Environmental Science & Public Health | Data for Development  
[github.com/DannyChris15](https://github.com/DannyChris15)

---

## Future Improvements

- Add geospatial mapping to visualize violations by location
- Extend thresholds to include EPA and Ghana EPA standards
- Build an automated alert system that flags new violations on data upload
- Deploy as a web dashboard using Streamlit

---

*Built as part of a portfolio demonstrating the application of data science tools to environmental public health monitoring.*
