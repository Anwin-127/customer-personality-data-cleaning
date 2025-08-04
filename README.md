# Netflix Movies and TV Shows — Data Cleaning and Preprocessing

## Overview

This project contains a Jupyter Notebook for data cleaning and preprocessing of the [Netflix Movies and TV Shows Kaggle dataset](https://www.kaggle.com/datasets/shivamb/netflix-shows).  
The notebook addresses common data quality issues and prepares the data for analysis or modeling.

## Contents

- `netflix_dataset.ipynb`: The notebook with code for data inspection, cleaning, and conversion.
- `netflix_titles_cleaned.csv`: The resulting cleaned dataset (generated from the notebook).
- `README.md`: Project overview and cleaning summary.

## Cleaning & Preprocessing Steps

- **Removed duplicates** (if any).
- **Standardized text formatting** for key columns.
- **Handled missing values**:
    - Dropped rows where critical information (like title) was missing.
- **Converted date formats**:
    - `date_added` converted to a consistent datetime format (`yyyy-mm-dd`).
- **Checked and fixed data types**:
    - Set appropriate types: e.g., `release_year` as integer, `date_added` as datetime, categorical columns as `category`.
- **Renamed columns**:
    - All columns renamed to lower case and snake_case.
- **General formatting**:
    - Trimmed spaces, uniform case, and removed inconsistent entries.
- **(Optional) Outlier treatment** for `release_year` (if any unrealistic years existed).

## Columns and Data Types

| Column        | Data Type    | Notes                                |
|---------------|-------------|--------------------------------------|
| show_id       | string      | Unique Netflix ID                    |
| type          | category    | Movie, TV Show                       |
| title         | string      | Movie/Show title                     |
| director      | string      | Director name                        |
| cast          | string      | Cast members                         |
| country       | string      | Country of origin                    |
| date_added    | datetime    | Date added to Netflix                |
| release_year  | int         | Year of release                      |
| rating        | category    | Content rating (e.g., TV-MA, PG-13)  |
| duration      | string      | Runtime or number of seasons         |
| listed_in     | string      | Genres                               |
| description   | string      | Description                          |

## How to Run

1. Download the original dataset from Kaggle.
2. Open `netflix_dataset.ipynb` in Jupyter Notebook or Jupyter Lab.
3. Run all the cells sequentially.
4. The cleaned file, `netflix_titles_cleaned.csv`, will be generated.

## Summary of Changes

- Duplicates removed.
- Columns standardized and with correct data types.
- Dates in uniform format.
- Missing values in essential columns dropped.
- Columns renamed for clarity and style consistency.

---

**Deliverables:**  
- Cleaned dataset (`netflix_titles_cleaned.csv`)
- Cleaning notebook (`netflix_dataset.ipynb`)
- This `README.md` summary
