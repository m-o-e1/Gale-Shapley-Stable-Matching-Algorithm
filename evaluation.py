
def calculate_rankings(matches, men_preferences, women_preferences):

    men_results = {}
    women_results = {}

    # Calculate each man's ranking of his final partner
    for man_id, woman_id in matches.items():

        rank = men_preferences[man_id].index(woman_id) + 1

        men_results[man_id] = rank

    # Calculate each woman's ranking of her final partner
    for man_id, woman_id in matches.items():

        rank = women_preferences[woman_id].index(man_id) + 1

        women_results[woman_id] = rank

    return men_results, women_results


def check_stability(matches, men_preferences, women_preferences):

    blocking_pairs = []

    # Check every possible man-woman combination
    for man_id, preferences in men_preferences.items():

        current_woman = matches[man_id]

        # Check women the man is not currently matched with
        for woman_id in preferences:

            if woman_id == current_woman:
                continue

            # Does the man prefer this woman over his current partner?
            man_prefers_other = (
                preferences.index(woman_id)
                < preferences.index(current_woman)
            )

            # Find the woman's current partner
            current_partner = next(
                matched_man
                for matched_man, matched_woman in matches.items()
                if matched_woman == woman_id
            )

            # Does the woman prefer this man over her current partner?
            woman_prefers_other = (
                women_preferences[woman_id].index(man_id)
                < women_preferences[woman_id].index(current_partner)
            )

            # Both prefer each other: blocking pair found
            if man_prefers_other and woman_prefers_other:

                blocking_pairs.append({
                    "man": man_id,
                    "woman": woman_id
                })

    return blocking_pairs


def calculate_satisfaction(men_results, women_results):

    # Average preference ranking for each group
    men_average = sum(men_results.values()) / len(men_results)

    women_average = sum(women_results.values()) / len(women_results)

    # Count first-choice matches
    men_first_choices = sum(
        1 for rank in men_results.values() if rank == 1
    )

    women_first_choices = sum(
        1 for rank in women_results.values() if rank == 1
    )

    # Count participants matched within their top three
    men_top_three = sum(
        1 for rank in men_results.values() if rank <= 3
    )

    women_top_three = sum(
        1 for rank in women_results.values() if rank <= 3
    )

    return {
        "men_average": men_average,
        "women_average": women_average,
        "men_first_choices": men_first_choices,
        "women_first_choices": women_first_choices,
        "men_top_three": men_top_three,
        "women_top_three": women_top_three
    }


def display_evaluation(matches, men_results, women_results):

    print("\n========================================")
    print(" PARTICIPANT SATISFACTION")
    print("========================================")

    print("\nMEN:")

    for man_id, rank in men_results.items():

        print(f"{man_id}: Matched with rank #{rank}")

    print("\nWOMEN:")

    for woman_id, rank in women_results.items():

        print(f"{woman_id}: Matched with rank #{rank}")

    # Calculate satisfaction statistics
    statistics = calculate_satisfaction(
        men_results, women_results
    )

    print("\n========================================")
    print(" SATISFACTION STATISTICS")
    print("========================================")

    print(
        f"Men's Average Partner Ranking: "
        f"{statistics['men_average']:.2f}"
    )

    print(
        f"Women's Average Partner Ranking: "
        f"{statistics['women_average']:.2f}"
    )

    print(
        f"Men Matched with First Choice: "
        f"{statistics['men_first_choices']}/20"
    )

    print(
        f"Women Matched with First Choice: "
        f"{statistics['women_first_choices']}/20"
    )

    print(
        f"Men Matched within Top 3: "
        f"{statistics['men_top_three']}/20"
    )

    print(
        f"Women Matched within Top 3: "
        f"{statistics['women_top_three']}/20"
    )

    return statistics
