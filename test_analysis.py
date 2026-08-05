from app.analysis.career_analysis import analyze_user

analysis = analyze_user()

print("=" * 60)
print("ATLAS INTELLIGENCE ENGINE")
print("=" * 60)

print()
print("Top Recommendation")
print("------------------")
print(analysis.top_recommendation.career)

print()
print(f"Confidence: {analysis.top_recommendation.confidence}%")

print()
print("Missing Skills")

for gap in analysis.top_recommendation.missing_skills:
    print(f"- {gap.skill}")