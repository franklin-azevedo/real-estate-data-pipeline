# 🏢 Amsterdam Real Estate Market: End-to-End Web Scraping & EDA Pipeline

An end-to-end Python data engineering and exploratory data analysis (EDA) pipeline that extracts live residential rental listings from **Amsterdam (Netherlands)** via real-time web scraping, transforms unstructured data into analytical features, and delivers key visual real estate metrics.

---

## 🎯 Executive Summary & Key Findings

* **Furnishing Premium:** Fully **Furnished** properties command the highest market average rental price per square meter (**€38.94/m²**), followed closely by **Upholstered** properties (**€37.60/m²**).
* **Area vs. Total Rent:** Strong positive correlation (**r = 0.83**) between total property surface area (m²) and monthly rental price.
* **Price/m² vs. Surface:** Negative correlation (**r = -0.42**) between unit surface area and price per square meter, indicating smaller apartments exhibit higher relative unit costs.

---

## 🛠️ Project Architecture & Tech Stack

* **Web Scraping:** `Requests` (HTTP Client with User-Agent headers) + `BeautifulSoup4` (DOM Parsing & Extraction).
* **Data Manipulation & Transformation:** `Pandas` + `NumPy`.
* **Data Visualization:** `Seaborn` + `Matplotlib` (Custom EUR currency formatting).
* **Modular Code:** Reusable utility functions in `src/utils.py`.

```text
real-estate-data-pipeline/
├── data/
│   ├── raw/                # Raw scraped JSON payloads from Pararius
│   └── processed/          # Cleaned CSV analytical dataset
├── notebooks/
│   ├── 01_data_acquisition.ipynb   # Live Web Scraping (Pararius HTML)
│   ├── 02_data_preparation.ipynb   # Cleaning, Imputation & Feature Engineering
│   └── 03_eda_and_reporting.ipynb  # Visual Analytics & Plot Generation
├── output/
│   ├── chart/              # Generated High-Res Visualizations
│   └── report/             # Output summary reports
├── src/
│   └── utils.py            # Helper modules (Currency Formatters)
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 🚀 How to Run locally

### 1. Prerequisites & Environment Setup
```bash
# Clone the repository
git clone [https://github.com/](https://github.com/)<YOUR-GITHUB-USERNAME>/real-estate-data-pipeline.git
cd real-estate-data-pipeline

# Create and activate environment
conda create -n etl python=3.11 -y
conda activate etl

# Install dependencies
pip install -r requirements.txt
```

### 2. Pipeline Execution
Execute the notebooks in sequence:
1. `notebooks/01_data_acquisition.ipynb`: Scrapes live listings from Pararius Netherlands and exports `pararius_raw_listings.json`.
2. `notebooks/02_data_preparation.ipynb`: Cleans currencies, extracts surface area (m²), and generates `price_per_m2`.
3. `notebooks/03_eda_and_reporting.ipynb`: Generates statistical visual charts saved directly into `output/chart/`.

---

## 📊 Visual Highlights

### 1. Average Rent per m² by Interior Condition
![Average Price per m²](output/chart/price_per_m2_by_interior.png)

### 2. Property Size vs. Monthly Rent
![Surface vs Rent](output/chart/surface_vs_rent.png)

### 3. Rental Metrics Correlation Matrix
![Correlation Matrix](output/chart/correlation_matrix.png)