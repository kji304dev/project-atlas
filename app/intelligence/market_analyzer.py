from sqlalchemy import func

from app.core.database import SessionLocal

from app.models.skill import Skill
from app.models.job_skill import JobSkill
from app.models.skill_relationship import SkillRelationship
from app.models.skill_intelligence import SkillIntelligence


def calculate_skill_intelligence():
    """
    Calculate market intelligence scores for every skill.

    Metrics:
    - Number of jobs requiring the skill
    - Number of skill relationships
    - Overall intelligence score
    """

    session = SessionLocal()

    try:

        skills = session.query(Skill).all()

        for skill in skills:

            job_count = (
                session.query(JobSkill)
                .filter(
                    JobSkill.skill_id == skill.id
                )
                .count()
            )

            relationship_count = (
                session.query(SkillRelationship)
                .filter(
                    (SkillRelationship.skill_a_id == skill.id)
                    |
                    (SkillRelationship.skill_b_id == skill.id)
                )
                .count()
            )

            #
            # Initial scoring model
            #
            # This is intentionally simple.
            # We will improve this later.
            #
            intelligence_score = (
                (job_count * 10)
                +
                (relationship_count * 5)
            )

            existing = (
                session.query(SkillIntelligence)
                .filter(
                    SkillIntelligence.skill_id == skill.id
                )
                .first()
            )

            if existing:

                existing.job_count = job_count
                existing.relationship_count = relationship_count
                existing.intelligence_score = intelligence_score

            else:

                intelligence = SkillIntelligence(
                    skill_id=skill.id,
                    job_count=job_count,
                    relationship_count=relationship_count,
                    intelligence_score=intelligence_score,
                )

                session.add(intelligence)


        session.commit()

    finally:
        session.close()


def display_skill_intelligence():

    session = SessionLocal()

    try:

        results = (
            session.query(
                Skill,
                SkillIntelligence
            )
            .join(
                SkillIntelligence,
                Skill.id == SkillIntelligence.skill_id
            )
            .order_by(
                SkillIntelligence.intelligence_score.desc()
            )
            .all()
        )


        print("\nSkill Intelligence Ranking")
        print("=" * 50)


        for skill, intelligence in results:

            print(
                f"{skill.name:<20}"
                f"Score: {intelligence.intelligence_score}"
                f" | Jobs: {intelligence.job_count}"
                f" | Relationships: {intelligence.relationship_count}"
            )


    finally:
        session.close()