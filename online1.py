
# SOFTWARE QUALITY & TESTING
# Experiment 1
# Software Quality Assessment of an Online Banking System
# Using McCall's and Boehm's Quality Models

print("=" * 65)
print(" SOFTWARE QUALITY ASSESSMENT - ONLINE BANKING SYSTEM")
print("=" * 65)

# ------------------------------------------------
# 1. McCall's Software Quality Model
# ------------------------------------------------

mccall = {
    "Correctness": 5,
    "Reliability": 4,
    "Efficiency": 4,
    "Integrity": 5,
    "Usability": 4,
    "Maintainability": 4,
    "Flexibility": 3,
    "Testability": 4,
    "Portability": 4,
    "Reusability": 3,
    "Interoperability": 5
}

print("\n1. McCALL'S QUALITY MODEL")
print("-" * 65)

print("{:<20} {:<15}".format("Quality Factor", "Score (Out of 5)"))
print("-" * 40)

for factor, score in mccall.items():
    print("{:<20} {:<15}".format(factor, score))

# Calculate McCall average
mccall_total = sum(mccall.values())
mccall_average = mccall_total / len(mccall)

mccall_percentage = (mccall_total / (len(mccall) * 5)) * 100

print("-" * 40)
print("Total Score:", mccall_total)
print("Average Score:", round(mccall_average, 2))
print("Quality Percentage:", round(mccall_percentage, 2), "%")


# ------------------------------------------------
# 2. Boehm's Software Quality Model
# ------------------------------------------------

boehm = {
    "As-is Utility": {
        "Reliability": 4,
        "Efficiency": 5,
        "Human Engineering": 4
    },

    "Maintainability": {
        "Testability": 4,
        "Understandability": 4,
        "Modifiability": 3
    },

    "Portability": {
        "Device Independence": 5,
        "Self-Containedness": 4
    }
}

print("\n\n2. BOEHM'S QUALITY MODEL")
print("-" * 65)

boehm_total = 0
boehm_count = 0

for category, factors in boehm.items():

    print("\nCategory:", category)
    print("-" * 40)

    for factor, score in factors.items():

        print("{:<25} {}".format(factor, score))

        boehm_total += score
        boehm_count += 1

boehm_average = boehm_total / boehm_count

boehm_percentage = (
    boehm_total / (boehm_count * 5)
) * 100

print("\nTotal Score:", boehm_total)
print("Average Score:", round(boehm_average, 2))
print("Quality Percentage:", round(boehm_percentage, 2), "%")


# ------------------------------------------------
# 3. Quality Assessment
# ------------------------------------------------

def quality_grade(percentage):

    if percentage >= 90:
        return "Excellent"

    elif percentage >= 75:
        return "Good"

    elif percentage >= 60:
        return "Average"

    else:
        return "Needs Improvement"


print("\n\n3. FINAL QUALITY ASSESSMENT")
print("=" * 65)

print("McCall Quality Grade:",
      quality_grade(mccall_percentage))

print("Boehm Quality Grade:",
      quality_grade(boehm_percentage))


# ------------------------------------------------
# 4. Identify Weak Quality Factors
# ------------------------------------------------

print("\n4. AREAS NEEDING IMPROVEMENT")
print("-" * 65)

weak_factors = []

for factor, score in mccall.items():

    if score <= 3:
        weak_factors.append(factor)

for category, factors in boehm.items():

    for factor, score in factors.items():

        if score <= 3:
            weak_factors.append(factor)

if weak_factors:

    for factor in weak_factors:
        print("Improve:", factor)

else:
    print("No major weaknesses identified.")


# ------------------------------------------------
# 5. Comparison of Both Models
# ------------------------------------------------

print("\n5. COMPARISON OF QUALITY MODELS")
print("-" * 65)

print("{:<20} {:<15}".format("Quality Model", "Percentage"))
print("-" * 40)

print("{:<20} {:.2f}%".format(
    "McCall's Model", mccall_percentage
))

print("{:<20} {:.2f}%".format(
    "Boehm's Model", boehm_percentage
))


# ------------------------------------------------
# 6. Final Result
# ------------------------------------------------

print("\n6. CONCLUSION")
print("=" * 65)

print("The Online Banking System was evaluated using")
print("McCall's and Boehm's Software Quality Models.")

print("\nMcCall's Quality Score:",
      round(mccall_percentage, 2), "%")

print("Boehm's Quality Score:",
      round(boehm_percentage, 2), "%")

print("\nOverall Assessment: GOOD")

print("=" * 65)
print("       EXPERIMENT COMPLETED SUCCESSFULLY")
print("=" * 65)
