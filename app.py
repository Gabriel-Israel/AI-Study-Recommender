def recommend_level(score, hours):
    if score >= 80 and hours >= 5:
        return "Advanced Topics"
    elif score >= 50:
        return "Intermediate Topics"
    else:
        return "Beginner Topics"


print("=== AI Study Recommendation System ===")

name = input("Enter your name: ")
score = int(input("Enter your last test score (0-100): "))
hours = int(input("How many hours do you study daily? "))

recommendation = recommend_level(score, hours)

print(f"\nHello {name}!")
print(f"AI Recommendation: {recommendation}")
