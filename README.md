# zomato-data-analysis-using-python

## Overview

Analysing the costumers preferences and restaurant trends is important for making informed business decisions in food industry. Using Python to anaylze "Zomato restaurant" dataset to find meaningfull insights:

- What kind of restaurants make up our platform?
- How many partners accept online orders and table bookings?
- What does a typical rating look like?
- Do restaurants with online ordering get better ratings?
- What budget for two pepole is most common?
- Which types rely most on online ordering?

## Workflow
1. Load and check the data
2. Clean it: rename columns, convert ratings to numbers, check duplicates and missing values
3. Visualize the results and save it

## Tools
Python (pandas, Matplotlib, seaborn, pathlib), Git and GitHub

## Project Structure
```
├── data/
│   ├── raw/Zomato-data.csv
│   └── cleaned/Zomato-data-cleaned.csv
├── images/
├── src/
│   ├── configs.py
│   ├── 01_data_cleaning.py
│   └── 02_visualization.py
├── requirements.txt
└── README.md
```
## How to Run
 
```bash
git clone 
cd https://github.com/SALAHDDINEDKAKI/zomato-data-analysis-using-python.git
 
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
 
python3 src/01_data_cleaning.py.py
python3 src/02_visualization.py.py

```

## Data Source
GeeksforGeeks, "Zomato Data Analysis Using Python": [https://www.geeksforgeeks.org/data-analysis/zomato-data-analysis-using-python/]

## Author

SALAHDDINE DKAKI - [LinkedIn](https://www.linkedin.com/in/salahddinedkaki/) · [GitHub](https://github.com/SALAHDDINEDKAKI)