import luigi
from pipeline.tasks import SaveAgeingToCSV

if __name__ == '__main__':
    luigi.build([SaveAgeingToCSV()], local_scheduler=True)
