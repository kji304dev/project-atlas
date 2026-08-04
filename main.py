from app.core.database import init_database
from app.services.ingestion import import_jobs
from app.services.profile import create_profile
from app.services.skill_extraction import process_jobs
from app.services.skill_analysis import analyze_skill_demand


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

    print("\nExtracting skills...")

    process_jobs()
    
    print("\nAnalyzing skill demand...")

    analyze_skill_demand()

    print("\nCreating user profile...")

    create_profile()

    print("\nAtlas is ready.")


if __name__ == "__main__":
    main()