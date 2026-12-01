
import random


def generate_preferences(participants, opposite_group):
    """
    Generate a randomized preference ranking for every participant.

    Each participant ranks all members of the opposite group.
    Rank 1 represents their most preferred choice.
    """

    preferences = {}

    # Create a preference list for each participant
    for participant in participants:

        # Get all IDs from the opposite group
        choices = [person["id"] for person in opposite_group]

        # Randomly shuffle the choices
        random.shuffle(choices)

        # Store the randomized ranking
        preferences[participant["id"]] = choices

    return preferences


def display_preferences(participants, preferences, opposite_group):

    # Create a lookup dictionary for participant names
    name_lookup = {
        person["id"]: person["name"]
        for person in opposite_group
    }

    for participant in participants:

        participant_id = participant["id"]
        participant_name = participant["name"]

        print(f"\n{participant_id} - {participant_name}")
        print("-" * 35)

        ranking = preferences[participant_id]

        for rank, opposite_id in enumerate(ranking, start=1):
            opposite_name = name_lookup[opposite_id]

            print(
                f"{rank:2}. {opposite_id} - {opposite_name}"
            )


def validate_preferences(preferences, participants, opposite_group):

    expected_ids = {
        person["id"] for person in opposite_group
    }

    # Check every participant's preference list
    for participant in participants:

        participant_id = participant["id"]
        ranking = preferences[participant_id]

        # Check that everyone has exactly 20 choices
        if len(ranking) != len(opposite_group):
            return False

        # Check that no participant appears more than once
        if len(set(ranking)) != len(ranking):
            return False

        # Check that nobody is missing
        if set(ranking) != expected_ids:
            return False

    return True
