# Ageing Fact Pipeline

## Overview

    This project computes ageing buckets and outstanding balances from invoice and payment data. The pipeline processes financial documents and classifies them based on ageing logic, useful for credit control and risk analysis.

---

## Project Structure

    ageing_fact_pipeline/
    ├── data/ # Raw input data (invoices.csv, credit_notes.csv, payments.csv)
    ├── output/ # Sample output (ageing_result.csv)
    ├── pipeline/ # Core processing logic
    │ └── ageing_logic.py
    ├── tests/ # Unit tests
    │ └── test_ageing_logic.py
    ├── main.py # Entry point to run the pipeline
    └── README.md # Project documentation

## How to Run

1. **Install dependencies** (if any): 
    pip3 install -r requirements.txt
2. **Run the pipeline:**
    python main.py

## Assumptions

- `document_type` includes only two values: `invoice` and `credit_note`.
- `payments` are mapped to documents via `document_id` and `document_type`.
- Ageing is calculated as the difference between `as_at_date` and `document_date` (not payment date).
- A document (invoice or credit note) can be partially paid multiple times via multiple payments.
- Credit notes are treated similarly to invoices

## Scripts

- `pipeline/ageing_logic.py`: Contains `calculate_outstanding` and `compute_aging_buckets`.
- `main.py`: Loads data and runs pipeline.

---

## Unit Tests

Run tests using: cmd: pytest tests/

Test coverage includes:
- Outstanding amount calculation
- Ageing bucket classification