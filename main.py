from app.core.database import init_database
from app.services.ingestion import import_jobs


def print_banner():
    print("=" * 50)
    print("Project Atlas")
    print("Labor Market Intelligence Engine")
    print("=" * 50)


def main():
    print_banner()

    print("\nInitializing database...")

    init_database()

    print("Database initialized successfully.")

    print("\nImporting job data...")

    import_jobs("data/raw/jobs.csv")

    print("Job data imported successfully.")

    print("\nAtlas is ready.")


if __name__ == "__main__":
    main()