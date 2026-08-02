from app.core.database import init_database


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
    print("\nAtlas is ready.")


if __name__ == "__main__":
    main()