# AI Quality, Ethics and Bias Evaluation
# In an AI-Based Recruitment System

from collections import defaultdict

# Sample candidate dataset
candidates = [
    {"name": "Candidate 1", "group": "Group A",
     "skills": 8, "experience": 7, "education": 8, "actual": 1},

    {"name": "Candidate 2", "group": "Group A",
     "skills": 7, "experience": 8, "education": 7, "actual": 1},

    {"name": "Candidate 3", "group": "Group A",
     "skills": 5, "experience": 5, "education": 6, "actual": 0},

    {"name": "Candidate 4", "group": "Group A",
     "skills": 6, "experience": 5, "education": 6, "actual": 0},

    {"name": "Candidate 5", "group": "Group B",
     "skills": 8, "experience": 7, "education": 8, "actual": 1},

    {"name": "Candidate 6", "group": "Group B",
     "skills": 7, "experience": 6, "education": 7, "actual": 1},

    {"name": "Candidate 7", "group": "Group B",
     "skills": 6, "experience": 7, "education": 6, "actual": 1},

    {"name": "Candidate 8", "group": "Group B",
     "skills": 5, "experience": 5, "education": 6, "actual": 0}
]


# 1. AI Recruitment Prediction
def calculate_score(candidate):
    score = (
        candidate["skills"] * 0.50
        + candidate["experience"] * 0.30
        + candidate["education"] * 0.20
    )
    return score * 10


def predict(candidate):
    return 1 if calculate_score(candidate) >= 70 else 0


# 2. Accuracy Evaluation
def calculate_accuracy():
    correct = 0

    for candidate in candidates:
        if predict(candidate) == candidate["actual"]:
            correct += 1

    return (correct / len(candidates)) * 100


# 3. Group Selection Rate
def selection_rate():
    groups = defaultdict(list)

    for candidate in candidates:
        groups[candidate["group"]].append(
            predict(candidate)
        )

    rates = {}

    for group, values in groups.items():
        rates[group] = sum(values) / len(values)

    return rates


# 4. Bias Evaluation
def bias_evaluation(rates):
    difference = max(rates.values()) - min(rates.values())
    return difference * 100


# 5. Ethics Evaluation
def ethics_evaluation():
    print("\nETHICAL EVALUATION")
    print("-" * 40)

    ethics = {
        "Transparency": "Scoring formula is visible",
        "Privacy": "Synthetic candidate data used",
        "Accountability": "Human review required",
        "Explainability": "Candidate scores are understandable",
        "Fairness": "Group selection rates are monitored"
    }

    for key, value in ethics.items():
        print(key, ":", value)


# 6. Main Program
print("=" * 55)
print("AI RECRUITMENT SYSTEM")
print("QUALITY, ETHICS AND BIAS EVALUATION")
print("=" * 55)

print("\nCANDIDATE EVALUATION")
print("-" * 40)

for candidate in candidates:
    score = calculate_score(candidate)

    result = "SELECTED" if predict(candidate) else "NOT SELECTED"

    print(candidate["name"])
    print("Score:", score)
    print("Result:", result)
    print("-" * 30)


# Quality evaluation
accuracy = calculate_accuracy()

# Illustrative indicators, not measured system metrics
reliability = 90
efficiency = 85
consistency = 90
explainability = 80

quality_score = (
    accuracy + reliability + efficiency
    + consistency + explainability
) / 5

print("\nAI QUALITY EVALUATION")
print("-" * 40)

print("Accuracy:", accuracy, "%")
print("Reliability:", reliability, "%")
print("Efficiency:", efficiency, "%")
print("Consistency:", consistency, "%")
print("Explainability:", explainability, "%")

print("Overall AI Quality:",
      round(quality_score, 2), "%")


# Bias evaluation
rates = selection_rate()

print("\nBIAS EVALUATION")
print("-" * 40)

for group, rate in rates.items():
    print(group, "Selection Rate:", rate * 100, "%")

bias = bias_evaluation(rates)

print("Fairness Gap:", bias, "percentage points")


# Ethics evaluation
ethics_evaluation()


# Final result
print("\nFINAL ASSESSMENT")
print("-" * 40)

print("AI Quality Score:", round(quality_score, 2), "%")
print("Fairness Gap:", bias, "%")

print("Recommendation:")
print("Use AI as decision support with human supervision.")

print("=" * 55)