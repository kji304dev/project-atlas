import csv

from app.core.database import SessionLocal
from app.models.job import JobPosting


def import_jobs(file_path: str):
    """
    Import job postings from a CSV file into Atlas.
    """

    session = SessionLocal()

    try:
        with open(file_path, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                job = JobPosting(
                    title=row["title"],
                    company=row["company"],
                    url=row.get("url"),
                    description=row.get("description"),
                    location=row.get("location"),
                    remote_status=row.get("remote_status"),
                )

                session.add(job)

            session.commit()

    finally:
        session.close()