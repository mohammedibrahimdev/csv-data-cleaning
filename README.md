# CSV Data Cleaning Project

A Python and Pandas project that investigates and cleans the **UCI Online Retail Dataset**.

The goal is to understand real-world data quality issues before modifying or deleting any records, define evidence-based cleaning rules, and build a reusable data cleaning pipeline.

**Current Status:** Data investigation complete. Cleaning strategy documentation is the next phase. No cleaning rules have been implemented yet.

---

## Table of Contents

1. [Overview](#1-overview)
2. [Tech Stack](#2-tech-stack)
3. [Dataset](#3-dataset)
4. [Project Approach](#4-project-approach)
5. [Investigation Progress](#5-investigation-progress)
6. [Key Findings](#6-key-findings)
7. [Cleaning Strategy (Upcoming)](#7-cleaning-strategy-upcoming)
8. [Project Roadmap](#8-project-roadmap)
9. [Planned Outputs](#9-planned-outputs)
10. [Learning Objectives](#10-learning-objectives)

---

## 1. Overview

Real-world datasets are rarely clean. The UCI Online Retail dataset contains:

- Missing values and duplicate records
- Cancelled transactions and negative quantities
- Zero and negative prices
- Missing and inconsistent product descriptions
- Unusual StockCode patterns
- Missing customer identifiers
- Special country categories

Instead of removing problem records immediately, this project investigates each issue to understand what the records may represent. The findings then drive the cleaning rules, which are defined before any pipeline code is written.

---

## 2. Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data analysis and cleaning |
| NumPy | Numerical operations |
| Git / GitHub | Version control and project documentation |
| Pytest | Planned testing framework |

---

## 3. Dataset

**Dataset:** UCI Online Retail Dataset
**Original shape:** 541,909 rows × 8 columns

| Column | Description |
|---|---|
| `InvoiceNo` | Invoice identifier. Prefix `C` indicates a cancellation |
| `StockCode` | Product or stock identification code |
| `Description` | Product description |
| `Quantity` | Number of units in a transaction |
| `InvoiceDate` | Transaction date and time |
| `UnitPrice` | Price per unit |
| `CustomerID` | Customer identification number |
| `Country` | Country associated with the transaction |

---

## 4. Project Approach

1. Load the raw dataset
2. Explore its structure and data types
3. Profile missing values and duplicate records
4. Investigate each column
5. Identify unusual transaction patterns
6. Document the investigation findings
7. Define cleaning strategies and business rules
8. Implement reusable cleaning functions
9. Validate the cleaned dataset
10. Generate cleaned and rejected datasets
11. Test and document the pipeline

Investigation and cleaning are deliberately separate stages: records are understood first, then a decision is made about them.

---

## 5. Investigation Progress

All eight original columns have been investigated.

| Column | Status | Investigation Focus |
|---|---|---|
| `InvoiceNo` | Complete | Cancellation invoice patterns |
| `StockCode` | Complete | Unusual stock codes and code patterns |
| `Description` | Complete | Missing, multiple and suspicious descriptions |
| `Quantity` | Complete | Negative quantities and transaction patterns |
| `InvoiceDate` | Complete | Datetime conversion and invalid dates |
| `UnitPrice` | Complete | Negative and zero prices |
| `CustomerID` | Complete | Missing values and transaction patterns |
| `Country` | Complete | Country distribution and consistency |

---

## 6. Key Findings

### 6.1 Findings at a Glance

- **5,268 duplicate records** detected (not yet removed).
- **9,288 cancellation rows** (`C` prefix), all with negative quantity.
- **1,336 negative-quantity rows without a `C` prefix.** All have zero price and no CustomerID.
- **2 negative-price rows** (`Adjust bad debt`) that look like accounting adjustments.
- **24.93% of rows have no CustomerID**, spread across different transaction types and countries, so missing CustomerID does not automatically mean a bad transaction.
- **Hong Kong has 100% missing CustomerID**, while the United Kingdom has the largest absolute count.
- **0 invalid dates** and **0 missing countries.**
- **United Kingdom makes up about 91.43%** of all rows.

### 6.2 Dataset Profile

| Metric | Result |
|---|---:|
| Original rows | 541,909 |
| Original columns | 8 |
| Duplicate records detected | 5,268 |
| Rows after duplicate removal (analysis only) | 536,641 |
| Missing Description values | 1,454 |
| Missing CustomerID values | 135,080 |
| Available CustomerID values | 406,829 |
| Invalid InvoiceDate values | 0 |

Duplicates have been identified but not yet removed.

### 6.3 InvoiceNo

- Investigated invoice numbers beginning with the `C` prefix.
- Identified **9,288** cancellation rows, and every one has a negative Quantity.

The `C` prefix is useful for classifying transactions, but cancellations should not automatically be treated as invalid data.

### 6.4 StockCode

Investigated unusual StockCode patterns, including codes ending in `B` or `C`.

| Metric | Result |
|---|---:|
| Records with StockCodes ending in `B` or `C` (among negative-quantity records) | 182 |
| Unique StockCodes | 148 |
| Related transaction records retrieved | 3,747 |

The 148 StockCodes were then analysed by description and quantity patterns.

### 6.5 Description

Description patterns across the 148 investigated StockCodes:

| Category | StockCode Count |
|---|---:|
| Multiple non-null descriptions | 51 |
| One non-null description | 83 |
| No non-null description | 14 |
| **Total** | **148** |

- 137 distinct StockCode–Description combinations exist among the codes with multiple descriptions.
- Keyword filtering for suspicious descriptions (`wet/rusty`, `wet damaged`, `check`, `wet pallet`, `wet?`) found **22 records**.
- All 22 have UnitPrice = 0, a missing CustomerID, and Country = United Kingdom.
- Most have negative Quantity; one has positive Quantity.

> **Hypothesis:** these may represent warehouse damage, damaged stock or inventory adjustments. This is not a confirmed business interpretation and needs further validation.

### 6.6 Quantity

| Metric | Count |
|---|---:|
| Negative Quantity records | 10,624 |
| Cancellation rows with `C` prefix | 9,288 |
| Negative Quantity without `C` prefix | 1,336 |

The 1,336 negative-quantity records without a `C` prefix:

- All have a missing CustomerID.
- All have UnitPrice = 0.
- 862 have a missing Description; 474 have a non-null Description.

Negative quantities may represent returns, adjustments or other business activity, so they should not be deleted automatically. These records need careful classification first.

### 6.7 InvoiceDate

- Converted to Pandas datetime format, with error handling to catch invalid values.
- Invalid dates found: **0**.
- Added `Year` and `Month` as derived columns for analysis. These are not part of the original 8 columns.

### 6.8 UnitPrice

- **2 records** have a negative UnitPrice of `-11062.06`.
- Both have Description `Adjust bad debt`, StockCode `B`, and a missing CustomerID.

> **Hypothesis:** these are accounting adjustments rather than ordinary product sales. This needs business-context validation before any cleaning decision. Zero-price records also need investigation rather than automatic deletion.

### 6.9 CustomerID

| Metric | Result |
|---|---:|
| Total rows | 541,909 |
| Missing CustomerID | 135,080 |
| Available CustomerID | 406,829 |
| Missing percentage | 24.93% |

**By invoice prefix** (among the 135,080 missing records):

| Invoice Prefix | Records |
|---|---:|
| Does not start with `C` | 134,697 |
| Starts with `C` | 383 |

Missing CustomerID is therefore not limited to cancellations.

**By Quantity:**

| Quantity Category | Records |
|---|---:|
| Positive | 133,361 |
| Negative | 1,719 |
| Zero | 0 |

**By UnitPrice:**

| UnitPrice Category | Records |
|---|---:|
| Positive | 132,603 |
| Negative | 2 |
| Zero | 2,475 |

**Quantity vs. UnitPrice** (UnitPrice "nonzero" includes the 2 negative-price rows):

| Quantity < 0 | UnitPrice nonzero | UnitPrice zero |
|---|---:|---:|
| False | 132,222 | 1,139 |
| True | 383 | 1,336 |

Records with missing CustomerID show several distinct transaction patterns, so missing customer information does not by itself make a transaction invalid.

**By country** (countries with at least one missing CustomerID; 9 of 38):

| Country | Total Rows | Missing CustomerID | Missing % |
|---|---:|---:|---:|
| Hong Kong | 288 | 288 | 100.00% |
| Unspecified | 446 | 202 | 45.29% |
| United Kingdom | 495,478 | 133,600 | 26.96% |
| Israel | 297 | 47 | 15.82% |
| Bahrain | 19 | 2 | 10.53% |
| EIRE | 8,196 | 711 | 8.67% |
| Switzerland | 2,002 | 125 | 6.24% |
| Portugal | 1,519 | 39 | 2.57% |
| France | 8,557 | 66 | 0.77% |

- The United Kingdom has the highest **number** of missing records.
- Hong Kong has the highest missing **percentage**.
- The remaining 29 country categories have no missing CustomerID values.

Comparing count with percentage shows both the volume and the severity of the missing data.

### 6.10 Country

| Metric | Result |
|---|---:|
| Missing Country values | 0 |
| Unique Country categories | 38 |
| United Kingdom rows | 495,478 |
| United Kingdom share of dataset | ≈ 91.43% |

- No obvious leading or trailing spaces.
- No obvious capitalization inconsistencies.
- No obvious duplicate representations (such as `France` and `FRANCE`).

**Special categories investigated:**

| Country | Total Rows | Unique Invoices | Unique Customers |
|---|---:|---:|---:|
| EIRE | 8,196 | 360 | 3 |
| European Community | 61 | 5 | 1 |
| RSA | 58 | 1 | 1 |
| Unspecified | 446 | 13 | 4 |

`nunique()` excludes missing CustomerID values by default, so "Unique Customers" means distinct *identifiable* CustomerIDs, not necessarily all actual customers.

These categories are preserved for now. Their presence does not automatically indicate invalid data.

---

## 7. Cleaning Strategy (Upcoming)

The next step is a separate cleaning strategy document:

`docs/CLEANING_STRATEGY.md`

It will contain:

- Identified data quality issues and the evidence for each
- Proposed cleaning actions and the reasoning behind them
- Record rejection and preservation rules
- Data validation requirements
- Expected pipeline outputs

**Scope by column:**

| Column | Issues to Address |
|---|---|
| `InvoiceNo` | Cancellation classification |
| `StockCode` | Unusual codes and special identifiers |
| `Description` | Missing and suspicious descriptions |
| `Quantity` | Negative and unusual quantities |
| `InvoiceDate` | Date validation |
| `UnitPrice` | Negative and zero prices |
| `CustomerID` | Missing customer identifiers |
| `Country` | Special and unspecified categories |

**Open questions the strategy needs to answer:**

- Are the 5,268 duplicates true duplicates, or legitimate repeated line items?
- How should cancellations (`C` prefix) be kept and classified?
- How should the 1,336 zero-price, no-CustomerID negative-quantity records be treated?
- What should happen to the 2 `Adjust bad debt` records?
- Should records with missing CustomerID be rejected, or kept as "unknown customer"?
- How should zero-price records with positive quantity be handled?
- Should special country categories (`Unspecified`, `European Community`, `RSA`, `EIRE`) be kept as-is or standardised?

---

## 8. Project Roadmap

- [x] **Phase 1:** Load and understand the dataset
- [x] **Phase 2:** Initial data profiling
- [x] **Phase 3:** Investigate all eight columns
- [ ] **Phase 4:** Define and document cleaning strategies
- [ ] **Phase 5:** Implement reusable cleaning functions
- [ ] **Phase 6:** Validate cleaned data
- [ ] **Phase 7:** Generate output files
- [ ] **Phase 8:** Implement testing and logging
- [ ] **Phase 9:** Final documentation and GitHub review

---

## 9. Planned Outputs

| File | Purpose |
|---|---|
| `cleaned_data.csv` | Records accepted after applying cleaning rules |
| `rejected_data.csv` | Records rejected by defined validation rules |
| `summary.json` | Cleaning statistics and execution summary |
| `cleaning.log` | Pipeline execution history and errors |

---

## 10. Learning Objectives

This project focuses on practical data engineering skills rather than simply removing nulls and duplicates:

- Understand unfamiliar real-world datasets
- Perform structured data profiling
- Identify and investigate data quality issues
- Analyse missing values and transaction anomalies
- Distinguish between invalid and merely unusual records
- Make evidence-based cleaning decisions
- Build reusable Python and Pandas cleaning functions
- Implement data validation and testing
- Generate structured pipeline outputs
- Maintain professional Git and GitHub practices

It is a foundation for more advanced data engineering work, including ETL pipelines and data warehouses.