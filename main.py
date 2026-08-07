from app.core.database import init_database
from app.services.ingestion import import_jobs
from app.services.profile import create_profile
from app.services.skill_extraction import process_jobs
from app.services.skill_analysis import analyze_skill_demand
from app.services.career_paths import seed_career_paths
from app.services.career_requirements import load_career_requirements
from app.services.career_matching import analyze_career_matches
from app.services.transition_scoring import analyze_transition_scores
from app.services.recommendations import generate_recommendations
from app.intelligence.relationship_builder import build_skill_relationships
from app.intelligence.market_analyzer import (
    calculate_skill_intelligence,
    display_skill_intelligence,
)
from app.intelligence.cluster_discovery import discover_clusters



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
    
    print()
    print("\nBuilding skill intelligence graph...")
    build_skill_relationships()

    print("Skill intelligence graph built successfully.")
    
    print("\nAnalyzing skill demand...")

    analyze_skill_demand()

    print("\nCalculating skill intelligence...")

    calculate_skill_intelligence()

    print("\nBuilding capability intelligence...")

    from app.intelligence.capability_engine import build_capabilities

    build_capabilities()

    print("Capability intelligence built successfully.")

    print("\nBuilding evidence intelligence...")

    from app.intelligence.evidence_engine import build_evidence

    build_evidence()

    print("Evidence intelligence built successfully.")

    print("\nBuilding evidence-skill relationships...")

    from app.intelligence.evidence_skill_engine import (
    build_evidence_skill_relationships
    )

    build_evidence_skill_relationships()

    print(
    "Evidence-skill relationships built successfully."
    )
    
    print("\nDiscovering capability clusters...")

    discover_clusters()
    
    print("\nDisplaying skill intelligence...")

    display_skill_intelligence()
    
    print("\nLoading career paths...")

    seed_career_paths()

    print("\nLoading career requirements...")

    load_career_requirements()

    print("\nCreating user profile...")

    create_profile()

    print("\nAnalyzing career matches...")

    analyze_career_matches()

    print("\nCalculating transition scores...")

    analyze_transition_scores()

    print("\nGenerating recommendations...")

    generate_recommendations()

    
    print("\nAtlas is ready to help you find your next career move!")


if __name__ == "__main__":
    main()