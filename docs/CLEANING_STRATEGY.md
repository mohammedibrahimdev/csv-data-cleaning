# Data Cleaning Strategy

## 1. Project Overview

This document defines the data cleaning rules and decisions
for the Online Retail dataset.

The purpose is to establish a clear strategy for handling
identified data quality issues before implementing the
cleaning pipeline in Python.

The cleaning process aims to:

- Preserve useful transaction information.
- Handle missing and invalid values appropriately.
- Identify suspicious records without automatically deleting them.
- Maintain transparency through documented cleaning rules.
- Validate the quality of the final dataset.

## 2. Dataset Information

- Dataset: UCI Online Retail
- Original Rows: 541,909
- Original Columns: 8
- Investigation Status: Complete
- Cleaning Strategy Status: In Progress
- Implementation Status: Not Started

## 3. Cleaning Rules

### Rule 1: Missing CustomerID

**Issue:**

Some records contain missing values in the CustomerID column.

**Investigation Evidence:**

- Total records: 541,909
- Missing CustomerID records: 135,080
- Available CustomerID records: 406,829
- Missing percentage: 24.93%

**Decision:**

Retain records with missing CustomerID values.

**Reason:**

The absence of CustomerID does not necessarily make
the entire transaction invalid.

These records may still contain useful information,
including InvoiceNo, StockCode, Description, Quantity,
InvoiceDate, UnitPrice, and Country.

Removing all records with missing CustomerID values
could result in unnecessary loss of transaction data.

**Implementation:**

Missing CustomerID values will not be used as an
automatic rejection condition.

**Validation:**

After implementing the cleaning pipeline, verify that
records with missing CustomerID values are preserved.

**Decision Status:** Proposed