from collections import defaultdict

from app.core.database import SessionLocal

from app.models.skill import Skill
from app.models.skill_relationship import SkillRelationship
from app.models.capability_cluster import CapabilityCluster
from app.models.cluster_skill import ClusterSkill


def discover_clusters():

    session = SessionLocal()

    try:

        relationships = (
            session.query(SkillRelationship)
            .all()
        )

        graph = defaultdict(set)


        for relationship in relationships:

            graph[
                relationship.skill_a_id
            ].add(
                relationship.skill_b_id
            )

            graph[
                relationship.skill_b_id
            ].add(
                relationship.skill_a_id
            )


        visited = set()
        clusters = []


        for skill_id in graph:

            if skill_id in visited:
                continue


            cluster = set()

            stack = [skill_id]


            while stack:

                current = stack.pop()

                if current in visited:
                    continue

                visited.add(current)

                cluster.add(current)

                for neighbor in graph[current]:

                    if neighbor not in visited:
                        stack.append(neighbor)


            if len(cluster) >= 2:

                clusters.append(cluster)


        for skill_group in clusters:

            cluster = CapabilityCluster(
                name="Emerging Capability Cluster",
                description="Discovered from skill relationships.",
                strength=len(skill_group),
                skill_count=len(skill_group),
            )

            session.add(cluster)

            session.flush()


            for skill_id in skill_group:

                session.add(
                    ClusterSkill(
                        cluster_id=cluster.id,
                        skill_id=skill_id,
                    )
                )


        session.commit()

        print(
            f"Discovered {len(clusters)} capability clusters."
        )


    finally:

        session.close()