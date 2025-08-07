import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd
from datetime import datetime
from pipeline.ageing_logic import calculate_outstanding, compute_aging_buckets

def test_calculate_outstanding():
    documents = pd.DataFrame([
        {"id": "inv_001", "total_amount": 300, "document_type":"invoice"},
        {"id": "cr_001", "total_amount": 100, "document_type":"credit_note"},
    ])
    payments = pd.DataFrame(
        [
            {"document_id": "inv_001", "document_type": "invoice", "amount_paid":100},
            {"document_id": "cr_001", "document_type": "credit_note", "amount_paid":100},
        ]
    )

    result = calculate_outstanding(documents, payments)
    assert len(result) == 1
    assert result.iloc[0]['id'] == 'inv_001'
    assert result.iloc[0]['outstanding'] == 200

def test_compute_aging_buckets():
    as_at = datetime.strptime("2025-07-07", "%Y-%m-%d")
    df = pd.DataFrame(
        [
            {"id": "inv_001", "class_id": "cls_01", "student_id": "stu_001", "document_type": "invoice", "document_date": datetime(2025, 8, 1), "outstanding": 100, "centre_id": "C01"},
            {"id": "inv_002", "class_id": "cls_02", "student_id": "stu_002", "document_type": "invoice", "document_date": datetime(2025, 5, 1), "outstanding": 200, "centre_id": "C01"},
            {"id": "inv_003", "class_id": "cls_03", "student_id": "stu_003", "document_type": "invoice", "document_date": datetime(2025, 12, 31), "outstanding": 300, "centre_id": "C02"},
        ]
    )
    result = compute_aging_buckets(df, as_at)
    
    for _, row in result.iterrows():
        bucket_cols = [col for col in result.columns if col.startswith("day_")]
        nonzero_buckets = [col for col in bucket_cols if row[col] > 0]
        assert len(nonzero_buckets) == 1