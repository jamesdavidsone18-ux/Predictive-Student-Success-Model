James Davidson
# Data Transformation Log: Predictive Student Success Module
 09-02-2026

## Phase 1: Ingestion & Environment Setup - 08-30-2026
### 🎯 Objective
- Establish the data baseline and configure environment dependencies.

### 📝 Log & Actions
- **Data Provenance:** Documented original source URLs, databases, API endpoints, or file paths.
- **Environment Configuration:** 
- **Initial Sanity Check:** Ran baseline shape checks on raw inputs.
  - *Baseline Shape:* `(4424 rows, 37 columns)`
  - *Storage Format:* raw CSV

---

## Phase 2: Data Cleaning & Preprocessing - 09-02-2026
### 🎯 Objective
- Resolve structural errors, map data encodings, and handle missing values to make data human-readable and clean.
- The raw dataset encodes critical student demographics as integers. To ensure the upcoming exploratory data analysis is intuitive and human - readable, these numeric codes must be translated into their descriptive string equivalents

### 📝 Log & Actions
- **Structural Integrity:** Standardized column names, trimmed column names to remove extra spaces, quotations, or other non-relevant symbols.
- **Categorical Remapping:** Isolated all static mapping schemas into a centralized mapping.py module to maintain code modularity and ensure reusability across future scripts.
  - Consolidated individual dictionaries into a single master_map dictionary, pairing dataframe column targets with their text value schemas
  - Implemented global remapping using student_data.replace(cfg.master_map)
  - Chose df.replace over df.map to safeguard data integrity; unmapped values or edge-case numeric values are preserved in place rather than silently written over with NaN
- **Type Casting:** 
- **Missing & Duplicate Strategy:** 
- **Data Validation & Shape Ledger:**
  - Data was pre-cleaned.
  - Shape check: verified data set dimensions remained unchanged at (rows, cols) post transformation, confirming no rows were dropped. Confirmed 0 unmapped values 
  - Data Type Audit: Ran df.info to verify columns updated successfully. Target columns now register as OBJECT data types, confirming successful string casting 
    - Executed df['Marital status'].unique() to confirm sample rows accurately reflect decoded strings.
    - created a separate .CSV to validate data using - student_data.to_csv('mapped_student_data.csv', index=False). Found mapping did not apply to some Mother's Occupations. updated mapping to ensure all integer values were mapped to string values

---

## Phase 3: Exploratory Data Analysis (EDA) - 09-02-2026
### 🎯 Objective
- profile 37 columns to isolate core demographics and skewness

### 📝 Log & Actions
- **Categorical Auditing:** Executed `df.describe(include='object')` to map high-frequency categories across text variables.
  - Created Distribution lists and exported that data to .csv file for easier viewing
  - Created Cross Tab of Target with Father's Occupation and exported it to CSV for easier viewing
- **Proportional Distributions:** Implemented automated value-count loops to calculate percentage leans for string classifications.
- **Statistical Significance (P-Value) Testing:** Transitioned from manual crosstab inspection to automated Chi-Square testing across features.
  - Evaluated p-values relative to the target variable (`Status`) to isolate high-impact variables and filter out random noise.
  -**P-Value Anomaly Investigation:** Investigated high p-value (0.67) on high-percentage feature (87% tuition dropout group). Audited raw sample counts and dataset baseline averages to isolate low statistical power / class imbalance traps.
  - - **Automated P-Value Loop Resolution:** Identified code logic bug causing a .67 p-value distortion for `Tuition fees up to date`. Corrected target indexing to 'Target'. 
  - Confirmed true p-value of 1.47e-179 on a 528-student group, validating tuition status as a primary predictor for the predictive modeling phase.
  -Identified logic error where `normalize='index'` was applied to contingency tables before running `chi2_contingency`. 
  - Normalization artificially compressed raw headcounts into proportions, causing the Chi-Square algorithm to underestimate statistical power and inflate p-values (e.g., distorting a true p-value of ~0 down to 0.67). Removed normalization to restore baseline sample metrics.
    -**Visualization:** created a visualization for dropout rate by course and dropout rate by tuition payment status
- **Descriptive Statistics:** 
- **Outlier Analysis:** 
- **Correlation & Distribution Checks:** 
- **Key Visualizations:** 

---

## [Phase 4: Feature Engineering & Transformation] - YYYY-MM-DD
### 🎯 Objective
- Construct new variables or mathematically scale data to better support modeling or deep reporting.

### 📝 Log & Actions
- **Derived Metrics:** Created new calculated fields from existing data (e.g., extracting `Month` from a `Timestamp`).
- **Encoding & Scaling:** Logged any numerical normalizations, min-max scaling, or one-hot encoding for categorical variables.
- **Feature Selection:** Dropped redundant or highly collinear columns to optimize processing.

---

## [Phase 5: Final Analytics, Modeling & Insights] - YYYY-MM-DD
### 🎯 Objective
- Extract the core answers, run statistical tests, or finalize machine learning models to answer the core business question.

### 📝 Log & Actions
- **Analytical Execution:** Outlined the primary models or mathematical aggregations applied.
- **Performance Evaluation:** Recorded model accuracy metrics, R-squared values, p-values, or confidence intervals.
- **Core Insights & Deliverables:** Summarized the top business takeaways found within the data.
- **Artifact Generation:** Saved final outputs (e.g., exported clean dataset to `processed_student_data.csv`, saved charts to `/outputs`).
