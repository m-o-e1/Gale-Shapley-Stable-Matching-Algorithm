
def gale_shapley(men, women, men_preferences, women_preferences):

    # Each woman is initially unmatched
    women_matches = {
        woman["id"]: None for woman in women
    }

    # Track which woman each man is matched with
    men_matches = {
        man["id"]: None for man in men
    }

    # Track the next woman each man should propose to
    next_choice = {
        man["id"]: 0 for man in men
    }

    # Convert women's preference lists into ranking dictionaries.
    # A smaller number means a more preferred man.
    women_rankings = {}

    for woman_id, ranking in women_preferences.items():
        women_rankings[woman_id] = {
            man_id: rank
            for rank, man_id in enumerate(ranking)
        }

    # Keep a record of every event
    events = []

    proposal_count = 0
    round_number = 0

    # Continue while at least one man is unmatched
    while None in men_matches.values():

        round_number += 1

        events.append(
            f"\n========== ROUND {round_number} =========="
        )

        # Store proposals received by each woman this round
        proposals = {
            woman["id"]: [] for woman in women
        }

        # STEP 1: Every unmatched man proposes
        for man in men:

            man_id = man["id"]

            if men_matches[man_id] is None:

                # Find his next available choice
                choice_index = next_choice[man_id]

                woman_id = men_preferences[man_id][choice_index]

                # Move to his next choice for future proposals
                next_choice[man_id] += 1

                # Record the proposal
                proposals[woman_id].append(man_id)

                proposal_count += 1

                events.append(
                    f"{man_id} proposes to {woman_id}"
                )

        # STEP 2: Each woman evaluates her proposals
        for woman in women:

            woman_id = woman["id"]

            new_proposals = proposals[woman_id]

            # Skip women who received no new proposals
            if not new_proposals:
                continue

            # Include her current partner, if she has one
            candidates = new_proposals.copy()

            current_partner = women_matches[woman_id]

            if current_partner is not None:
                candidates.append(current_partner)

            # Choose the man she ranks highest
            best_man = min(
                candidates,
                key=lambda man_id:
                    women_rankings[woman_id][man_id]
            )

            # Check whether she is accepting a new partner
            if current_partner is None:

                events.append(
                    f"{woman_id} accepts {best_man}"
                )

            elif best_man != current_partner:

                events.append(
                    f"{woman_id} replaces {current_partner} "
                    f"with {best_man}"
                )

                # The previous partner becomes unmatched
                men_matches[current_partner] = None

            # Update her current match
            women_matches[woman_id] = best_man
            men_matches[best_man] = woman_id

            # Reject every other candidate
            for man_id in candidates:

                if man_id != best_man and man_id in new_proposals:

                    events.append(
                        f"{woman_id} rejects {man_id}"
                    )

        # End of round
        events.append(
            f"End of Round {round_number}"
        )

    return men_matches, events, proposal_count, round_number
