# CSV Data Cleaning Project

A Python and Pandas project that investigates and cleans the **UCI Online Retail** dataset. The focus is on understanding real-world data quality issues *before* modifying or deleting any records, then turning those findings into a reliable, reusable cleaning pipeline.

**Status:** Investigation phase in progress (cleaning pipeline not yet implemented)

---

## Table of Contents

1. [Overview](#1-overview)
2. [Tech Stack](#2-tech-stack)
3. [Dataset](#3-dataset)
4. [Approach](#4-approach)
5. [Investigation Progress](#5-investigation-progress)
6. [Key Findings](#6-key-findings)
7. [Project Roadmap](#7-project-roadmap)
8. [Planned Outputs](#8-planned-outputs)
9. [Learning Objectives](#9-learning-objectives)

---

## 1. Overview

Real-world datasets are rarely clean. The Online Retail dataset contains:

- Missing values
- Duplicate records
- Cancelled transactions and negative quantities
- Zero and negative prices
- Inconsistent or suspicious product descriptions

Rather than dropping problem records right away, this project investigates each issue, forms a hypothesis about what the records represent, and only then defines a cleaning rule for it.

## 2. Tech Stack

- Python
- Pandas
- NumPy
- Git and GitHub

## 3. Dataset

**Source:** UCI Online Retail Dataset
**Size:** 541,909 rows × 8 columns

| Column | Description |
|---|---|
| `InvoiceNo` | Unique invoice number (prefix `C` indicates a cancellation) |
| `StockCode` | Product identification code |
| `Description` | Product description |
| `Quantity` | Number of units purchased |
| `InvoiceDate` | Date and time of the transaction |
| `UnitPrice` | Price per unit |
| `CustomerID` | Customer identification number |
| `Country` | Customer's country |

## 4. Approach

1. Load the raw dataset
2. Explore its structure
3. Profile columns and identify data quality issues
4. Investigate suspicious records
5. Define cleaning rules
6. Clean and validate the data
7. Generate cleaned and rejected datasets

## 5. Investigation Progress

| Column | Status | Focus of Investigation |
|---|---|---|
| `InvoiceNo` | Done | Identifying cancellations via the `C` prefix |
| `StockCode` | Done | Unusual stock codes and product-code patterns |
| `Description` | Done | Missing, multiple, and suspicious descriptions |
| `Quantity` | Done | Negative quantities and unusual transactions |
| `InvoiceDate` | Done | Datetime conversion and invalid-date checks |
| `UnitPrice` | Done | Negative and zero-price transactions |
| `CustomerID` | Partial | Missing values (pattern analysis pending) |
| `Country` | Partial | Full profile and consistency check pending |

> Completing an investigation does not mean a cleaning rule has been implemented. Rules are defined in a later phase.

## 6. Key Findings

### 6.1 Dataset Profile

| Metric | Result |
|---|---:|
| Original rows | 541,909 |
| Original columns | 8 |
| Duplicate records detected | 5,268 |
| Rows after duplicate removal (for analysis) | 536,641 |
| Missing `Description` values | 1,454 |
| Missing `CustomerID` values | 135,080 |

Duplicates have been identified but not yet removed from the pipeline.

### 6.2 InvoiceDate

- Converted to Pandas datetime format
- Invalid dates found: **0**
- Added `Year` and `Month` as derived columns

### 6.3 Quantity and Cancellations

| Metric | Count |
|---|---:|
| Records with negative quantity | 10,624 |
| Invoices starting with `C` (cancellations) | 9,288 |
| Negative quantity without `C` prefix | 1,336 |

Every cancellation row has a negative quantity. The 1,336 negative-quantity records without a `C` prefix still need further investigation.

### 6.4 UnitPrice

- 2 records have a negative `UnitPrice` (-11062.06), both described as `Adjust bad debt`.
- These look like accounting adjustments rather than product sales, so they should not be deleted before their business meaning is understood.

### 6.5 StockCode

- 182 records have StockCodes ending in `B` or `C`, covering **148 unique StockCodes**.
- All transactions for these StockCodes were retrieved (**3,747 records**) and analysed by description, negative quantity, and zero price.

### 6.6 Description

Description patterns across the 148 selected StockCodes:

| Category | StockCode Count |
|---|---:|
| Multiple descriptions | 51 |
| One description | 83 |
| No non-null description | 14 |
| **Total** | **148** |

- 137 distinct StockCode-Description combinations exist among the StockCodes with multiple descriptions.
- Text filtering for suspicious descriptions (for example `wet/rusty`, `wet damaged`, `check`, `wet pallet`, `wet?`) found **22 records**. All 22 have `UnitPrice = 0`, a missing `CustomerID`, and `Country = United Kingdom`. Most have negative quantities, and one has a positive quantity.
- **Hypothesis:** these represent warehouse, damaged-stock, or inventory-adjustment activity. This still needs business-context validation.

### 6.7 CustomerID and Country (in progress)

- **CustomerID:** 135,080 missing values. Next step is to check whether they are tied to specific transaction types, and how they relate to `Quantity`, `UnitPrice`, and `InvoiceNo`.
- **Country:** a full country-level profile and consistency check are pending.

## 7. Project Roadmap

- [x] **Phase 1:** Load and understand the dataset
- [x] **Phase 2:** Data profiling
- [ ] **Phase 3:** Investigate data quality issues *(in progress)*
  - [ ] CustomerID patterns
  - [ ] Country profile and consistency
- [ ] **Phase 4:** Define cleaning rules (duplicates, missing values, cancellations, negative quantities, zero/negative prices, suspicious descriptions)
- [ ] **Phase 5:** Implement the cleaning pipeline
- [ ] **Phase 6:** Validate the cleaned data
- [ ] **Phase 7:** Generate output files
- [ ] **Phase 8:** Testing and documentation

## 8. Planned Outputs

| File | Purpose |
|---|---|
| `cleaned_data.csv` | Records that pass all validation rules |
| `rejected_data.csv` | Records rejected, with the rule that rejected them |
| `summary.json` | Cleaning statistics and execution summary |

## 9. Learning Objectives

This project is not just about removing nulls and duplicates. It is about building the ability to:

- Understand unfamiliar datasets
- Identify and explain data quality problems
- Investigate unusual records before acting on them
- Make evidence-based cleaning decisions
- Build reusable data processing pipelines
- Validate data before it reaches downstream systems

It is a foundation for larger data engineering projects such as ETL pipelines and data warehouses.