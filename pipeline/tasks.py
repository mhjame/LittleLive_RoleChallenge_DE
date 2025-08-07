import luigi
import os
import pandas as pd
from datetime import datetime
from pipeline.ageing_logic import calculate_outstanding, compute_aging_buckets

class LoadRawData(luigi.Task):
    def output(self):
        return {
            "invoices": luigi.LocalTarget("data/invoices.csv"),
            "credit_notes": luigi.LocalTarget("data/credit_notes.csv"),
            "payments": luigi.LocalTarget("data/payments.csv"),
        }

class BuildAgeingTable(luigi.Task):
    as_at = luigi.Parameter(default="2025-07-07")

    def requires(self):
        return LoadRawData()

    def output(self):
        return luigi.LocalTarget("output/ageing_result.csv")

    def run(self):
        # Load CSVs
        inv = pd.read_csv(self.input()['invoices'].path, parse_dates=['invoice_date'], skipinitialspace=True)
        cr = pd.read_csv(self.input()['credit_notes'].path, parse_dates=['credit_note_date'], skipinitialspace=True)
        pay = pd.read_csv(self.input()['payments'].path, parse_dates=['payment_date'], skipinitialspace=True)

        # Normalize column names
        inv['document_type'] = 'invoice'
        inv.rename(columns={'invoice_date': 'document_date'}, inplace=True)
        cr['document_type'] = 'credit_note'
        cr.rename(columns={'credit_note_date': 'document_date'}, inplace=True)

        documents = pd.concat([inv, cr], ignore_index=True)

        as_at_date = datetime.strptime(self.as_at, "%Y-%m-%d")

        df_with_balance = calculate_outstanding(documents, pay)
        ageing_df = compute_aging_buckets(df_with_balance, as_at_date)


        output_path = self.output().path
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        ageing_df.to_csv(self.output().path, index=False)

class SaveAgeingToCSV(luigi.WrapperTask):
    def requires(self):
        return BuildAgeingTable()
