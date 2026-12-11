# Data Cleaning Strategy

## 1. Project Overview

This document defines the data cleaning rules and decisions
for the Online Retail dataset.

The purpose is to establish a clear strategy for handling
identified data quality issues before and during
implementation of the cleaning pipeline in Python.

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
- Cleaning Strategy Status: Complete
- Implementation Status: In Progress

## 3. Cleaning Rules

### Rule 1: Missing CustomerID

**Investigation Evidence:**

- Original records: 541,909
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

No filling or filtering performed.

**Validation:**

- Original missing CustomerID records: 135,080
- Missing CustomerID records after cleaning: 135,037
- The difference is due to duplicate removal.

**Status:** Implemented and Verified

---

### Rule 2: Negative Quantity

**Investigation Findings:**

- Original negative Quantity records: 10,624
- Cancellation records (InvoiceNo starts with C): 9,288
- Other negative Quantity records: 1,336

**Additional Investigation:**

All 1,336 non-C records have:
- Missing CustomerID
- UnitPrice equal to zero

Their descriptions include terms such as:
- check
- damages
- damaged
- thrown away
- unsaleable, destroyed

These records may represent stock-related adjustments,
but their exact business meaning is not confirmed.

**Cleaning Decision:**

- Retain all negative Quantity records.
- Do not convert negative quantities to positive.
- Do not automatically reject records based on negative Quantity.

**Reason:**

Negative quantities may represent legitimate cancellations,
returns, or adjustments.

The available evidence does not establish that
these records are invalid.

**Implementation:**

No filtering or modification performed.

**Validation:**

- Original negative Quantity records: 10,624
- Negative Quantity records after cleaning: 10,587

The difference is due to duplicate removal.

**Status:** Implemented and Verified

---

### Rule 3: Duplicate Records

**Investigation Findings:**

- Original rows: 541,909
- Rows belonging to duplicate groups: 10,147
- Unique duplicated row patterns: 4,879
- Extra duplicate occurrences: 5,268

**Cleaning Decision:**

Remove exact duplicate rows while keeping the first occurrence.

**Reason:**

Exact duplicate records contain identical values across
all columns.

Keeping redundant copies can affect transaction counts
and analysis.

**Implementation:**

Use Pandas drop_duplicates() with its default
keep='first' behaviour.

**Validation:**

- Original rows: 541,909
- Duplicate occurrences removed: 5,268
- Remaining rows: 536,641

**Status:** Implemented and Verified

---

### Rule 4: Zero UnitPrice

**Investigation Findings:**

- Original records with UnitPrice = 0: 2,515
- Records with missing CustomerID: 2,475
- Records with available CustomerID: 40
- Positive Quantity: 1,179
- Negative Quantity: 1,336
- Zero Quantity: 0
- No C-prefixed InvoiceNo records.

**Decision:**

Retain all records with zero UnitPrice.

**Reason:**

Zero-priced records contain different types of transactions.
Some have identifiable customers and ordinary product
descriptions.

The available data does not establish that these
records are invalid.

Zero UnitPrice alone is not sufficient justification
for removing a record.

**Implementation:**

No filtering or replacement performed.

**Validation:**

- Original zero UnitPrice records: 2,515
- Zero UnitPrice records after cleaning: 2,510
- Duplicate occurrences removed: 5

**Status:** Implemented and Verified

---

### Rule 5: Negative UnitPrice

**Investigation Findings:**

- Original negative UnitPrice records: 2
- Both records have UnitPrice = -11062.06.
- StockCode: B
- Description: Adjust bad debt
- InvoiceNo: A563186 and A563187
- Both records have missing CustomerID.

**Decision:**

Retain both negative UnitPrice records.

**Reason:**

The description suggests accounting adjustments.
However, the exact business meaning is not confirmed.

Therefore, negative UnitPrice alone is not sufficient
justification for removing these records.

**Implementation:**

No filtering or modification performed.

**Validation:**

- Original negative UnitPrice records: 2
- Negative UnitPrice records after cleaning: 2

Both records are retained.

**Status:** Implemented and Verified

---

### Rule 6: Missing Description

**Investigation Findings:**

- Original missing Description records: 1,454
- Positive Quantity: 592
- Negative Quantity: 862
- Zero Quantity: 0

**Decision:**

Retain records with missing Description values.

**Reason:**

Missing Description does not necessarily make
a transaction invalid.

Other useful information, such as StockCode,
InvoiceNo, Quantity, and UnitPrice, may still be available.

Filling descriptions without reliable information
could introduce incorrect data.

**Implementation:**

No filling or filtering performed.

**Validation:**

- Original missing Description records: 1,454
- Missing Description records after cleaning: 1,454

**Status:** Implemented and Verified

---

### Rule 7: InvoiceDate Conversion

**Investigation Findings:**

InvoiceDate is initially stored as a string column.

The dataset contains date values in the format:

%Y-%m-%d %H:%M:%S

**Decision:**

Convert InvoiceDate into a proper Pandas datetime datatype.

**Reason:**

A datetime datatype allows proper date-based operations,
filtering, sorting, and time-series analysis.

**Implementation:**

Use pd.to_datetime() with:

- Explicit date format: %Y-%m-%d %H:%M:%S
- errors='coerce'

**Validation:**

- Invalid dates after conversion: 0
- Final datatype: datetime64[us]

**Status:** Implemented and Verified

---

### Rule 8: Country

**Investigation Findings:**

- Original missing Country records: 0
- Original unique countries: 38

**Decision:**

Retain all Country values without modification.

**Reason:**

There are no missing Country values.

All 38 country categories are retained because
there is no sufficient justification for removing
or normalizing any category.

**Implementation:**

No filtering or normalization performed.

**Validation:**

- Missing Country records after cleaning: 0
- Unique countries after cleaning: 38

**Status:** Implemented and Verified

---

## 4. Implementation Summary

### Transformations Implemented

1. Exact duplicate removal using drop_duplicates().
2. InvoiceDate conversion using pd.to_datetime().

### Retention Decisions Verified

1. Missing CustomerID values.
2. Negative Quantity records.
3. Zero UnitPrice records.
4. Negative UnitPrice records.
5. Missing Description values.
6. Country values.

No records were removed based on these retention conditions.

## 5. Current Cleaning Results

| Metric | Result |
|---|---:|
| Original rows | 541,909 |
| Duplicate occurrences removed | 5,268 |
| Remaining rows | 536,641 |
| Original columns | 8 |
| Final columns | 8 |
| Invalid InvoiceDate values | 0 |
| Missing CustomerID | 135,037 |
| Missing Description | 1,454 |
| Negative Quantity | 10,587 |
| Zero UnitPrice | 2,510 |
| Negative UnitPrice | 2 |
| Missing Country | 0 |
| Unique countries | 38 |

## 6. Overall Project Status

- Investigation: Complete
- Cleaning Strategy: Complete
- Cleaning Transformations: Implemented
- Validation: Completed
- Final Output Generation: Pending
- Automated Testing: Pending
- Documentation Finalization: Pending