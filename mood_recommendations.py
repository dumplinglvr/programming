"""
MOODIFY - Mood Recommendation

"""

import os
import textwrap
import random

from shared import read_lines, ask_choice, ask_yes_no

WIDTH = 120

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")

# Read music data
def load_music_data():

    songs = []
    playlists = []
    listening_history = []

    # Read all three files
    song_lines = read_lines(song_file)
    playlist_lines = read_lines(playlist_file)
    listening_lines = read_lines(listening_file)

    # Check whether files were read successfully
    if song_lines is None or playlist_lines is None or listening_lines is None:
        return None

    # Read songs
    inside_comment = False

    for line in song_lines:
        line = line.strip()

        if '"""' in line:
            inside_comment = not inside_comment
            continue

        if inside_comment or not line:
            continue

        record = line.split(",")

        if len(record) == 6 and record[0] != "Song ID":
            songs.append(record)

    # Read playlists
    inside_comment = False

    for line in playlist_lines:
        line = line.strip()

        if '"""' in line:
            inside_comment = not inside_comment
            continue

        if inside_comment or not line:
            continue

        record = line.split(",")

        if len(record) == 3 and record[0] != "Playlist ID":
            playlists.append(record)

    # Read listening history
    inside_comment = False

    for line in listening_lines:
        line = line.strip()

        if '"""' in line:
            inside_comment = not inside_comment
            continue

        if inside_comment or not line:
            continue

        record = line.split(",")

        if len(record) == 3 and record[0] != "Song ID":
            listening_history.append(record)

    return songs, playlists, listening_history

# Display card information
def card_line(text, card_width):

    print(("║" + text.ljust(card_width) + "║").center(WIDTH))

# Calculate card width
def get_card_width(information, heading):

    longest_text = max(
        max(len(text) for text in information),
        len(heading)
    )

    return longest_text + 4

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

# Messages for each mood
mood_messages = {
    "Happy": "Keep that positive energy going! Let's find songs that make you smile.",
    "Sad": "It's okay to have a bad day. Let music bring you a little comfort.",
    "Relaxed": "Take a deep breath and enjoy the peaceful moments.",
    "Energetic": "You're full of energy! Let's find some beats to keep you moving.",
    "Focused": "Stay in your zone. Let's find music to keep you productive.",
    "Heartbroken": "Healing takes time. Let these songs accompany you through it.",
    "Anxious": "Take it one step at a time. Let music help you slow down.",
    "Sleepy": "Feeling tired? Let's find something to gently lift your energy.",
    "Stressed": "Take a little break. You deserve a moment to unwind.",
    "Bored": "Let's add some excitement to your day with fresh music!",
    "Motivated": "Keep pushing forward! Let's find songs that fuel your ambition.",
    "Excited": "Love that excitement! Let's find songs that match your vibe."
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

    choice = ask_choice(
        "\nChoose your mood (1-7): ",
        ["1", "2", "3", "4", "5", "6", "7"]
    )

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

        other_choice = ask_choice(
            "\nChoose your mood (1-6): ",
            ["1", "2", "3", "4", "5", "6"]
        )
            
        return other_moods[other_choice]

# Get playlist types from playlists.txt
def get_playlist_types():

    playlist_types = []

    playlist_lines = read_lines(playlist_file)

    if playlist_lines is None:
        return None

    for line in playlist_lines:
        data = line.strip().split(",")

        if len(data) == 3 and data[0] != "Playlist ID":

            playlist_type = data[2]

            if playlist_type.lower() not in [
                item.lower() for item in playlist_types
            ]:  
                playlist_types.append(playlist_type)

    return playlist_types


# Select playlist type
def select_playlist_type():

    playlist_types = get_playlist_types()

    if playlist_types is None:
        return None
    
    if len(playlist_types) == 0:
        print("\n✘ No playlist types available.")
        return None

    print("\nAvailable playlist types:")

    for i in range(len(playlist_types)):
        print("[" + str(i + 1) + "] " + playlist_types[i])

    valid_choices = []

    for i in range(len(playlist_types)):
        valid_choices.append(str(i + 1))

        
    choice = ask_choice(
        "\nChoose playlist type: ",
        valid_choices
    )

    return playlist_types[int(choice) - 1]

# Display a short message based on the selected mood
def display_mood_message(selected_mood):
    message = mood_messages.get(
        selected_mood,
        "Let's find some music that matches your mood!"
    )

    print()
    print(f"\n  Your Mood: {selected_mood}")
    print(f"\n  {message}")
    print()
    
# Display recommendations
def display_recommendations(selected_mood=None, selected_type=None):
    
     # Load music data
    data = load_music_data()

    if data is None:
        return

    songs, playlist_records, listening_records = data

    # Store playlist information
    playlists = {}

    for record in playlist_records:
        playlists[record[0]] = [record[1], record[2]]

    # Store listening information
    listening = {}

    for record in listening_records:

        try:
            play_count = int(record[1])
            rating = int(record[2])

            listening[record[0]] = [play_count, rating]

        except ValueError:
            continue

    # Prepare recommendations
    recommendations = []

    for data in songs:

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

    # Check recommendations
    if len(recommendations) == 0:
        print("\n✘ Sorry! No songs match your selected preferences.")
        return

    recommendations.sort(key=lambda song: song[8], reverse=True)

    # Fixed overall table width

    number_width = 4
    plays_width = 8
    rating_width = 12

    # Space between columns
    column_gap = 2

    remaining_width = WIDTH - (
        number_width + plays_width + rating_width + column_gap * 7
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
    print("Mood-based Recommendations".center(WIDTH))
    print("-" * WIDTH)

    print(
        "#".ljust(number_width) + " " * column_gap +
        "Title".ljust(title_width) + " " * column_gap +
        "Artist".ljust(artist_width) + " " * column_gap +
        "Genre".ljust(genre_width) + " " * column_gap +
        "Playlist".ljust(playlist_width) + " " * column_gap +
        "Type".ljust(type_width) + " " * column_gap +
        "Plays".ljust(plays_width) + " " * column_gap +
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
                (str(number) if i == 0 else "").ljust(number_width)
                + " " * column_gap +

                (title_lines[i] if i < len(title_lines) else "").ljust(title_width)
                + " " * column_gap +

                (artist_lines[i] if i < len(artist_lines) else "").ljust(artist_width)
                + " " * column_gap +

                (genre_lines[i] if i < len(genre_lines) else "").ljust(genre_width)
                + " " * column_gap +

                (playlist_lines[i] if i < len(playlist_lines) else "").ljust(playlist_width)
                + " " * column_gap +

                (type_lines[i] if i < len(type_lines) else "").ljust(type_width)
                + " " * column_gap +

                (plays if i == 0 else "").ljust(plays_width)
                + " " * column_gap +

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

    valid_choices = []

    for i in range(stay_choice):
        valid_choices.append(str(i + 1))

    change_choice = int(ask_choice(
        "\nChoose an option: ",
        valid_choices
    ))

    # User chooses a suggested mood
    if 1 <= change_choice <= len(suggestions):

        new_mood = suggestions[change_choice - 1]

        print("\nYour new mood:", new_mood)

        display_recommendations(new_mood, selected_type)

    # User chooses to stay
    elif change_choice == stay_choice:

        print("\nContinue enjoying your current mood!")

# Surprise Mood Discovery
def surprise_mood_discovery():

    # Load existing songs
    data = load_music_data()

    if data is None:
        return

    songs, playlists, listening_history = data
    
    # Get moods that actually exist in songs.txt
    available_moods = list(set(song[5] for song in songs))

    if not available_moods:
        print("\nNo songs available for Surprise Mood Discovery.")
        return

    while True:

        # Randomly select a mood
        selected_mood = random.choice(available_moods)

        print()
        print("=" * 47 + " 🎲 SURPRISE MOOD DISCOVERY " + "=" * 47)
        print("\n" + "Moodify has selected a surprise mood for you!".center(WIDTH))

        # Display the mood message
        display_mood_message(selected_mood)

        # Display recommended songs
        display_recommendations(selected_mood)

        # Ask whether user wants another surprise
        if not refresh_recommendations():
            break
          
# Mood Listening Statistics
def mood_listening_statistics():

    data = load_music_data()

    if data is None:
        return

    songs, playlists, listening_history = data

    mood_plays = {}

    # Match songs with listening records
    for song in songs:

        song_id = song[0]
        mood = song[5]

        for record in listening_history:

            if record[0] == song_id:

                try:
                    plays = int(record[1])
                except ValueError:
                    continue

                if mood not in mood_plays:
                    mood_plays[mood] = 0

                mood_plays[mood] += plays

    # Calculate total plays
    total_plays = sum(mood_plays.values())

    print()
    heading = "MOOD-BASED LISTENING STATISTICS"

    if total_plays == 0:
        print("\nNo listening activity recorded yet.")
        return

    # Find most listened mood
    most_listened = max(mood_plays, key=mood_plays.get)

    # Prepare information
    information = []

    label_width = 22

    for mood, plays in sorted(mood_plays.items()):
        information.append(
            f"{mood:<{label_width}} : {str(plays) + ' plays':<15}"
    )

    information.append(
        f"{'Total Listening Plays':<{label_width}} : {total_plays}"
    )

    information.append(
       f"{'Most Listened Mood':<{label_width}} : {most_listened}"
    )

    # Display statistics card
    card_width = get_card_width(information, heading)

    print(("╔" + "═" * card_width + "╗").center(WIDTH))
    print(("║" + heading.center(card_width) + "║").center(WIDTH))
    print(("╠" + "═" * card_width + "╣").center(WIDTH))

    for text in information[:-2]:
        card_line(text, card_width)

    print(("╠" + "═" * card_width + "╣").center(WIDTH))

    for text in information[-2:]:
        card_line(text, card_width)

    print(("╚" + "═" * card_width + "╝").center(WIDTH))
    
# Ask whether to refresh recommendations
def refresh_recommendations():

    choice = ask_yes_no(
        "\n\nWould you like to refresh your recommendations? (Y/N): "
    )

    if not choice:
        print("\nReturning to Discover My Mood Menu...")

    return choice

# Discover My Mood Menu
def discover_my_mood():

    while True:

        print()
        print("=" * 49 + " 💭 DISCOVER MY MOOD 💭 " + "=" * 49)
        print()

        print("┌─────────────────────────────────────┐".center(WIDTH))
        print("│  Choose your recommendation method  │".center(WIDTH))
        print("├─────────────────────────────────────┤".center(WIDTH))
        print("│  [1] Recommend by Song Mood         │".center(WIDTH))
        print("│  [2] Recommend by Playlist Type     │".center(WIDTH))
        print("│  [3] Recommend by Both              │".center(WIDTH))
        print("│  [4] Back to Mood Menu              │".center(WIDTH))
        print("└─────────────────────────────────────┘".center(WIDTH))

        choice = ask_choice(
            "\nChoose a method (1-4): ",
            ["1", "2", "3", "4"]
        )

        if choice == "1":

            # Recommend by song mood
            selected_mood = select_mood()

            display_mood_message(selected_mood)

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

            display_mood_message(selected_mood)

            selected_type = select_playlist_type()

            if selected_type is not None:

                print("Your selected playlist type:", selected_type)

                display_recommendations(selected_mood, selected_type)

                suggest_positive_mood(selected_mood, selected_type)

        elif choice == "4":
            print("Returning to Discover My Mood Menu...")
            break

        # Ask whether to refresh recommendations
        if choice in ["1", "2", "3"]:

            if not refresh_recommendations():
                break


# Main Mood Recommendations Menu
def mood_recommendations():

    while True:

        print()
        print("=" * 48 + " ☺ MOOD RECOMMENDATIONS ☺ " + "=" * 48)
        print()

        print("┌─────────────────────────────────────┐".center(WIDTH))
        print("│          MOOD RECOMMENDATIONS       │".center(WIDTH))
        print("├─────────────────────────────────────┤".center(WIDTH))
        print("│  [1] Discover My Mood               │".center(WIDTH))
        print("│  [2] Surprise Mood Discovery        │".center(WIDTH))
        print("│  [3] Mood-Based Listening Statistics│".center(WIDTH))
        print("│  [4] Back to Main Menu              │".center(WIDTH))
        print("└─────────────────────────────────────┘".center(WIDTH))

        choice = ask_choice(
            "\nChoose an option (1-4): ",
            ["1", "2", "3", "4"]
        )
            
        if choice == "1":

            discover_my_mood()

        elif choice == "2":
            surprise_mood_discovery()

        elif choice == "3":

            mood_listening_statistics()

            input("\nPress Enter to return to Discover My Mood Menu...")
    
        elif choice == "4":
            print("\nReturning to Main Menu...")
            break

