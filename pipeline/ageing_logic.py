import pandas as pd

from datetime import datetime

def calculate_outstanding(documents, payments):
    """ Calculate outstanding amounts for each document based on payments."""

    #Sum up payments for each document
    payments_sum = payments.groupby(['document_id', 'document_type'])['amount_paid'].sum().reset_index()
    merged = pd.merge(documents, payments_sum, how='left',
                      left_on=['id', 'document_type'], right_on=['document_id', 'document_type'])
    merged['amount_paid'] = merged['amount_paid'].fillna(0)
    merged['outstanding'] = merged['total_amount'] - merged['amount_paid']
    return merged[merged['outstanding'] > 0]

def compute_aging_buckets(df, as_at_date):
    """Calculate the date interval and assign it to the corresponding bucket."""
    def get_bucket(days):
        if 0 <= days <= 30:
            return 'day_30'
        elif 31 <= days <= 60:
            return 'day_60'
        elif 61 <= days <= 90:
            return 'day_90'
        elif 91 <= days <= 120:
            return 'day_120'
        elif 121 <= days <= 150:
            return 'day_150'
        elif 151 <= days <= 180:
            return 'day_180'
        else:
            return 'day_180_and_above'

    rows = []
    for _, row in df.iterrows():
        days_diff = (as_at_date - row['document_date']).days
        bucket = get_bucket(days_diff)
        row_dict = {
            'centre_id': row['centre_id'],
            'class_id': row['class_id'],
            'document_id': row['id'],
            'document_date': row['document_date'],
            'student_id': row['student_id'],
            'document_type': row['document_type'],
            'as_at_date': as_at_date,
            # các bucket
            'day_30': 0, 'day_60': 0, 'day_90': 0, 'day_120': 0,
            'day_150': 0, 'day_180': 0, 'day_180_and_above': 0
        }
        row_dict[bucket] = row['outstanding']
        rows.append(row_dict)
    return pd.DataFrame(rows)