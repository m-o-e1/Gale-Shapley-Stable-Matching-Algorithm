
import random


def generate_participants():

    # Names available for randomly generated men
    male_names = [
        "James", "Michael", "Daniel", "David", "Joseph",
        "Matthew", "Andrew", "Joshua", "Christopher", "Anthony",
        "William", "Benjamin", "Samuel", "Nathan", "Ryan",
        "Ethan", "Alexander", "Noah", "Gabriel", "Elijah",
        "Marcus", "Jordan", "Caleb", "Isaiah", "Adrian"
    ]

    # Names available for randomly generated women
    female_names = [
        "Olivia", "Emma", "Sophia", "Ava", "Isabella",
        "Mia", "Amelia", "Charlotte", "Harper", "Evelyn",
        "Abigail", "Emily", "Elizabeth", "Sofia", "Ella",
        "Grace", "Chloe", "Victoria", "Lily", "Aria",
        "Naomi", "Zoe", "Layla", "Nora", "Maya"
    ]

    # Randomly select 20 unique names from each group
    selected_men = random.sample(male_names, 20)
    selected_women = random.sample(female_names, 20)

    # Create participant records with unique IDs
    men = []

    for i, name in enumerate(selected_men, start=1):
        men.append({
            "id": f"M{i}",
            "name": name
        })

    women = []

    for i, name in enumerate(selected_women, start=1):
        women.append({
            "id": f"W{i}",
            "name": name
        })

    return men, women
