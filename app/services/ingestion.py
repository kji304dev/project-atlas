import csv

from app.core.database import SessionLocal
from app.models.job import JobPosting
from app.models.skill import Skill
from app.models.job_skill import JobSkill


def import_jobs(file_path: str):
    """
    Import job postings from a CSV file into Atlas.

    Existing jobs are skipped so that running the
    ingestion process repeatedly does not create
    duplicate postings.
    """

    session = SessionLocal()

    imported_count = 0
    skipped_count = 0

    try:

        with open(
            file_path,
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                title = row["title"].strip()
                company = row["company"].strip()
                url = row.get("url")

                if url:
                    url = url.strip()

                existing = None

                # Prefer URL as the unique identifier when available.
                if url:
                    existing = (
                        session.query(JobPosting)
                        .filter(JobPosting.url == url)
                        .first()
                    )

                # Fall back to title + company when no URL exists.
                if existing is None:
                    existing = (
                        session.query(JobPosting)
                        .filter(
                            JobPosting.title == title,
                            JobPosting.company == company,
                        )
                        .first()
                    )

                if existing:
                    skipped_count += 1
                    continue

                job = JobPosting(
                    title=title,
                    company=company,
                    url=url,
                    description=row.get("description"),
                    location=row.get("location"),
                    remote_status=row.get("remote_status"),
                )

                session.add(job)
                session.flush()

                imported_count += 1

        session.commit()

        print(
            f"Jobs imported: {imported_count}"
        )

        print(
            f"Duplicate jobs skipped: {skipped_count}"
        )

    finally:
        session.close()