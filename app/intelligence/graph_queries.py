from app.core.database import SessionLocal

from app.models.skill import Skill
from app.models.skill_relationship import SkillRelationship


def top_related_skills(skill_name: str, limit: int = 10):
    """
    Display the strongest relationships for a given skill.

    Example:
        top_related_skills("Python")
    """

    session = SessionLocal()

    try:

        skill = (
            session.query(Skill)
            .filter(
                Skill.name.ilike(skill_name)
            )
            .first()
        )

        if skill is None:
            print(f"\nSkill '{skill_name}' not found.")
            return

        relationships = (
            session.query(SkillRelationship)
            .filter(
                (SkillRelationship.skill_a_id == skill.id)
                |
                (SkillRelationship.skill_b_id == skill.id)
            )
            .order_by(
                SkillRelationship.relationship_strength.desc(),
                SkillRelationship.co_occurrence_count.desc()
            )
            .limit(limit)
            .all()
        )

        print()
        print("=" * 65)
        print(f"Skills Most Related to {skill.name}")
        print("=" * 65)
        print(
            f"{'Skill':<20}"
            f"{'Strength':>12}"
            f"{'Co-Occurrences':>20}"
        )
        print("-" * 65)

        for relationship in relationships:

            other_skill_id = (
                relationship.skill_b_id
                if relationship.skill_a_id == skill.id
                else relationship.skill_a_id
            )

            other_skill = session.get(
                Skill,
                other_skill_id
            )

            if other_skill is None:
                continue

            print(
                f"{other_skill.name:<20}"
                f"{relationship.relationship_strength:>12.2f}"
                f"{relationship.co_occurrence_count:>20}"
            )

        print()

    finally:

        session.close()