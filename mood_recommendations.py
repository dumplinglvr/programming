"""
MOODIFY - Mood Recommendation

"""

import os
import textwrap

WIDTH = 120

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")

# Song moods
mood_names = {
    "1": "Happy",
    "2": "Sad",
    "3": "Relaxed",
    "4": "Energetic",
    "5": "Focused",
    "6": "Heartbroken"
}

other_moods = {
    "1": "Anxious",
    "2": "Sleepy",
    "3": "Stressed",
    "4": "Bored",
    "5": "Motivated",
    "6": "Excited"
}

# Positive mood suggestions
positive_mood_suggestions = {
    "Sad": ["Happy", "Relaxed"],
    "Heartbroken": ["Happy", "Energetic"],
    "Anxious": ["Relaxed"],
    "Stressed": ["Relaxed", "Happy"],
    "Sleepy": ["Energetic"],
    "Bored": ["Excited", "Energetic"]
}

# Select song mood
def select_mood():

    print()
    print("How are you feeling today?".center(WIDTH))
    print()
    print("[1] ☀ Happy".ljust(20).center(WIDTH))
    print("[2] 🌧 Sad".ljust(20).center(WIDTH))
    print("[3] 🌙 Relaxed".ljust(20).center(WIDTH))
    print("[4] 🔥 Energetic".ljust(20).center(WIDTH))
    print("[5] 📚 Focused".ljust(20).center(WIDTH))
    print("[6] 💔 Heartbroken".ljust(20).center(WIDTH))
    print("[7] 💭 Other Mood".ljust(20).center(WIDTH))

    while True:
        choice = input("\nChoose your mood (1-7): ").strip()

        if choice in mood_names:
            return mood_names[choice]

        elif choice == "7":

            print()
            print("Other Mood".center(WIDTH))
            print()
            print("[1] 😰 Anxious".ljust(20).center(WIDTH))
            print("[2] 😴 Sleepy".ljust(20).center(WIDTH))
            print("[3] 😫 Stressed".ljust(20).center(WIDTH))
            print("[4] 😐 Bored".ljust(20).center(WIDTH))
            print("[5] 💪 Motivated".ljust(20).center(WIDTH))
            print("[6] 🤩 Excited".ljust(20).center(WIDTH))

            while True:
                other_choice = input("\nChoose your mood (1-6): ").strip()

                if other_choice in other_moods:
                    return other_moods[other_choice]

                print("\n✘ Invalid choice! Please select 1-6.")

        else:
            print("\n✘ Invalid choice! Please select 1-7.")


# Get playlist types from playlists.txt
def get_playlist_types():

    playlist_types = []

    try:
        with open(playlist_file, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) == 3 and data[0] != "Playlist ID":

                    playlist_type = data[2]

                    if playlist_type.lower() not in [
                        item.lower() for item in playlist_types
                    ]:
                        playlist_types.append(playlist_type)

    except FileNotFoundError:
        print("\n✘ Playlist file not found.")

    return playlist_types


# Select playlist type
def select_playlist_type():

    playlist_types = get_playlist_types()

    if len(playlist_types) == 0:
        print("\n✘ No playlist types available.")
        return None

    print("\nAvailable playlist types:")

    for i in range(len(playlist_types)):
        print("[" + str(i + 1) + "] " + playlist_types[i])

    while True:
        choice = input("\nChoose playlist type: ").strip()

        if choice.isdigit():

            choice = int(choice)

            if 1 <= choice <= len(playlist_types):
                return playlist_types[choice - 1]

        print("\n✘ Invalid choice! Please select a valid option.")


# Display recommendations
def display_recommendations(selected_mood=None, selected_type=None):
    
    # Read playlist information
    playlists = {}

    try:
        with open(playlist_file, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) == 3 and data[0] != "Playlist ID":
                    playlists[data[0]] = [data[1], data[2]]

    except FileNotFoundError:
        if selected_type is not None:
            print("\n✘ Playlist file not found.")
            return

    # Read listening information
    listening = {}

    try:
        with open(listening_file, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) == 3 and data[0] != "Song ID":
                    try:
                        play_count = int(data[1])
                        rating = int(data[2])

                        listening[data[0]] = [play_count, rating]

                    except ValueError:
                        continue

    except FileNotFoundError:
        print("\n✘ Listening file not found.")
        return

    # Read song information
    recommendations = []

    try:
        with open(song_file, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) == 6 and data[0] != "Song ID":

                    song_id = data[0]
                    title = data[1]
                    artist = data[2]
                    genre = data[3]
                    playlist_id = data[4]
                    song_mood = data[5]

                    playlist_name = "None"
                    playlist_type = "None"

                    # Get playlist information
                    if playlist_id in playlists:
                        playlist_name = playlists[playlist_id][0]
                        playlist_type = playlists[playlist_id][1]

                    # Check song mood
                    mood_match = (
                        selected_mood is None
                        or song_mood.lower() == selected_mood.lower()
                    )

                    # Check playlist type
                    type_match = (
                        selected_type is None
                        or playlist_type.lower() == selected_type.lower()
                    )

                    # Recommend songs matching the selected conditions
                    if mood_match and type_match:

                        play_count = 0
                        rating = 0

                        if song_id in listening:
                            play_count = listening[song_id][0]
                            rating = listening[song_id][1]

                        # Calculate recommendation score
                        score = 3 + rating + (play_count // 5)

                        recommendations.append([
                            title, artist, genre,
                            playlist_name, playlist_type,
                            song_mood, play_count, rating, score
                        ])

    except FileNotFoundError:
        print("\n✘ Song file not found.")
        return

    # Check recommendations
    if len(recommendations) == 0:
        print("\n✘ Sorry! No songs match your selected preferences.")
        return

    recommendations.sort(key=lambda song: song[8], reverse=True)

    # Fixed overall table width

    number_width = 4
    plays_width = 8
    rating_width = 12

    remaining_width = WIDTH - (
        number_width + plays_width + rating_width
    )

    title_width = int(remaining_width * 0.30)
    artist_width = int(remaining_width * 0.20)
    genre_width = int(remaining_width * 0.12)
    playlist_width = int(remaining_width * 0.23)

    type_width = remaining_width - (
        title_width + artist_width + genre_width + playlist_width
    )

    # Display recommendations
    print()
    print("Mood Recommendations".center(WIDTH))
    print("-" * WIDTH)

    print(
        "#".ljust(number_width) +
        "Title".ljust(title_width) +
        "Artist".ljust(artist_width) +
        "Genre".ljust(genre_width) +
        "Playlist".ljust(playlist_width) +
        "Type".ljust(type_width) +
        "Plays".ljust(plays_width) +
        "Rating".ljust(rating_width)
    )

    print("-" * WIDTH)

    # Display recommendations
    number = 1

    for song in recommendations:

        title = song[0]
        artist = song[1]
        genre = song[2]
        playlist = song[3]
        playlist_type = song[4]
        plays = str(song[6])
        rating = song[7]

        # Show rating as stars
        if isinstance(rating, (int, float)) and 1 <= rating <= 5:
            stars = "★" * int(rating) + "☆" * (5 - int(rating))
        else:
            stars = "Not rated"

        # Wrap long text
        title_lines = textwrap.wrap(title, title_width) or [""]
        artist_lines = textwrap.wrap(artist, artist_width) or [""]
        genre_lines = textwrap.wrap(genre, genre_width) or [""]
        playlist_lines = textwrap.wrap(playlist, playlist_width) or [""]
        type_lines = textwrap.wrap(playlist_type, type_width) or [""]

        # Get the maximum number of lines
        max_lines = max(
            len(title_lines),
            len(artist_lines),
            len(genre_lines),
            len(playlist_lines),
            len(type_lines)
        )

        # Display each line
        for i in range(max_lines):

            print(
                (str(number) if i == 0 else "").ljust(number_width) +
                (title_lines[i] if i < len(title_lines) else "").ljust(title_width) +
                (artist_lines[i] if i < len(artist_lines) else "").ljust(artist_width) +
                (genre_lines[i] if i < len(genre_lines) else "").ljust(genre_width) +
                (playlist_lines[i] if i < len(playlist_lines) else "").ljust(playlist_width) +
                (type_lines[i] if i < len(type_lines) else "").ljust(type_width) +
                (plays if i == 0 else "").ljust(plays_width) +
                (stars if i == 0 else "").ljust(rating_width)
            )

        number += 1

    print("-" * WIDTH)
    print("Total recommendations:", len(recommendations))


# Positive mood suggestions
def suggest_positive_mood(selected_mood, selected_type=None):

    if selected_mood not in positive_mood_suggestions:
        return

    print()
    print("Feeling like changing your mood?".center(WIDTH))
    print()

    suggestions = positive_mood_suggestions[selected_mood]

    for i in range(len(suggestions)):
        print(("[" + str(i + 1) + "] " + suggestions[i]).ljust(30).center(WIDTH))

    # Stay option
    stay_choice = len(suggestions) + 1

    print(("[" + str(stay_choice) + "] Stay with my current mood").ljust(30).center(WIDTH))

    while True:
        change_choice = input("\nChoose an option: ").strip()

        if change_choice.isdigit():

            change_choice = int(change_choice)

            # User chooses a suggested mood
            if 1 <= change_choice <= len(suggestions):

                new_mood = suggestions[change_choice - 1]

                print("\nYour new mood:", new_mood)

                display_recommendations(new_mood, selected_type)
                break

            # User chooses to stay
            elif change_choice == stay_choice:
                print("\nContinue enjoying your current mood!")
                break

        print("\n✘ Invalid choice! Please select a valid option.")

# Ask whether to refresh recommendations
def refresh_recommendations():

    while True:
        choice = input(
            "\nWould you like to refresh your recommendations? (Y/N): "
        ).strip().upper()

        if choice == "Y":
            return True

        elif choice == "N":
            print("\nReturning to Main Menu...")
            return False

        else:
            print("\n✘ Invalid choice! Please enter Y or N.")
            
# Main recommendation function
def mood_recommendations():

    while True:

        print()
        print("=" * 48 + " ☺ MOOD RECOMMENDATION ☺ " + "=" * 47)
        print()

        print("┌─────────────────────────────────────┐".center(WIDTH))
        print("│  Choose your recommendation method  │".center(WIDTH))
        print("├─────────────────────────────────────┤".center(WIDTH))
        print("│  [1] Recommend by Song Mood         │".center(WIDTH))
        print("│  [2] Recommend by Playlist Type     │".center(WIDTH))
        print("│  [3] Recommend by Both              │".center(WIDTH))
        print("│  [4] Back to Main Menu              │".center(WIDTH))
        print("└─────────────────────────────────────┘".center(WIDTH))

        choice = input("\nChoose a method (1-4): ").strip()

        if choice == "1":

            # Recommend by song mood
            selected_mood = select_mood()

            print("\nYour selected mood:", selected_mood)

            display_recommendations(selected_mood)

            suggest_positive_mood(selected_mood)

        elif choice == "2":

            # Recommend by playlist type
            selected_type = select_playlist_type()

            if selected_type is not None:

                print("\nYour selected playlist type:", selected_type)
    
                display_recommendations(selected_type=selected_type)
                
        elif choice == "3":

            # Recommend by both mood and playlist type
            selected_mood = select_mood()

            selected_type = select_playlist_type()

            if selected_type is not None:

                print("\nYour selected mood:", selected_mood)
                print("Your selected playlist type:", selected_type)

                display_recommendations(selected_mood, selected_type)

                suggest_positive_mood(selected_mood, selected_type)

        elif choice == "4":
            break

        else:
            print("\n✘ Invalid choice! Please select 1-4.")
            continue

        # Ask whether to refresh recommendations
        if choice in ["1", "2", "3"]:

            if not refresh_recommendations():
                break
