from collections import Counter
from itertools import combinations

from app.core.database import SessionLocal

from app.models.job_skill import JobSkill
from app.models.skill_relationship import SkillRelationship


def build_skill_relationships():
    """
    Build a skill co-occurrence graph from JobSkill relationships.

    Every job contributes pairs of skills.

    Example:
        Job skills: [Python, SQL, AWS]

        Creates:
            Python-SQL
            Python-AWS
            SQL-AWS
    """

    session = SessionLocal()

    try:
        # Clear existing graph for rebuild
        session.query(SkillRelationship).delete()

        job_skill_rows = session.query(JobSkill).all()

        jobs = {}

        for row in job_skill_rows:
            jobs.setdefault(row.job_id, []).append(row.skill_id)

        pair_counter = Counter()

        for skill_ids in jobs.values():
            unique_skills = sorted(set(skill_ids))

            for pair in combinations(unique_skills, 2):
                pair_counter[pair] += 1

        if pair_counter:
            max_count = max(pair_counter.values())
        else:
            max_count = 1

        for (skill_a, skill_b), count in pair_counter.items():
            relationship = SkillRelationship(
                skill_a_id=skill_a,
                skill_b_id=skill_b,
                co_occurrence_count=count,
                relationship_strength=round(count / max_count, 3),
            )

            session.add(relationship)

        session.commit()

        print(f"Built {len(pair_counter)} skill relationships.")

    finally:
        session.close()