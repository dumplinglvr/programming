"""
MOODIFY - Mood Recommendation

"""

import os

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")

WIDTH = 80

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

# Mood and genre matching
mood_genres = {
    "Happy": ["Pop", "Dance", "Disco"],
    "Sad": ["R&B", "Acoustic", "Ballad"],
    "Relaxed": ["Lo-fi", "Jazz", "Ambient"],
    "Energetic": ["Rock", "EDM", "Hip-hop"],
    "Focused": ["Classical", "Instrumental"],
    "Heartbroken": ["R&B", "Ballad", "Acoustic"],
    "Anxious": ["Lo-fi", "Ambient", "Classical"],
    "Sleepy": ["Ambient", "Acoustic", "Lo-fi"],
    "Stressed": ["Lo-fi", "Classical", "Ambient"],
    "Bored": ["Pop", "Dance", "Hip-hop"],
    "Motivated": ["Pop", "Rock", "Hip-hop"],
    "Excited": ["Dance", "Pop", "EDM"]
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

def display_recommendations(selected_mood):

    selected_genres = mood_genres[selected_mood]

    # Read playlist information
    playlists = {}

    try:
        with open(playlist_file, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) == 3 and data[0] != "Playlist ID":
                    playlists[data[0]] = data[1]

    except FileNotFoundError:
        print("Playlist file not found.")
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
        print("Listening file not found.")
        return

    # Read song information and match genres
    recommendations = []

    try:
        with open(song_file, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) == 5 and data[0] != "Song ID":

                    song_id = data[0]
                    title = data[1]
                    artist = data[2]
                    genre = data[3]
                    playlist_id = data[4]

                    if genre.lower() in [g.lower() for g in selected_genres]:

                        play_count = 0
                        rating = 0

                        if song_id in listening:
                            play_count = listening[song_id][0]
                            rating = listening[song_id][1]

                        score = 3 + rating + (play_count // 5)

                        playlist_name = playlists.get(
                            playlist_id, "No Playlist"
                        )

                        recommendations.append([
                            title, artist, genre, playlist_name,
                            play_count, rating, score
                        ])

    except FileNotFoundError:
        print("Song file not found.")
        return

    # Check recommendations
    if len(recommendations) == 0:
        print("\nSorry! No songs match your current mood.")
        return

    recommendations.sort(key=lambda song: song[6], reverse=True)

    # Display recommendations
    print("\n" + "=" * 45)
    print("       YOUR RECOMMENDED SONGS")
    print("       Mood:", selected_mood)
    print("=" * 45)

    for i, song in enumerate(recommendations, start=1):

        print("\n" + "-" * 45)
        print("Recommendation", i)
        print("Song       :", song[0])
        print("Artist     :", song[1])
        print("Genre      :", song[2])
        print("Playlist   :", song[3])
        print("Play Count :", song[4])
        print("Rating     :", song[5], "/ 5")
        print("Score      :", song[6])

    print("\n" + "=" * 45)
    
def mood_recommendations():

    print()
    print("=" * 15 + " ≡ MOOD RECOMMENDATION ≡ " + "=" * 15)
    print()

    print("\nHow are you feeling today?")
    print("[1] ☀ Happy")
    print("[2] 🌧 Sad")
    print("[3] 🌙 Relaxed")
    print("[4] 🔥 Energetic")
    print("[5] 📚 Focused")
    print("[6] 💔 Heartbroken")
    print("[7] 💭 Other Mood")

    # Get user's mood
    while True:
        choice = input("\nChoose your mood (1-7): ").strip()

        if choice in mood_names:
            selected_mood = mood_names[choice]
            break

        elif choice == "7":

            print("\nSelect your mood:")
            print("[1] 😰 Anxious")
            print("[2] 😴 Sleepy")
            print("[3] 😫 Stressed")
            print("[4] 😐 Bored")
            print("[5] 💪 Motivated")
            print("[6] 🤩 Excited")

            while True:
                other_choice = input("\nChoose your mood (1-6): ").strip()

                if other_choice in other_moods:
                    selected_mood = other_moods[other_choice]
                    break
                else:
                    print("Invalid choice! Please select 1-6.")

            break

        else:
            print("Invalid choice! Please select 1-7.")

    print("\nYour selected mood:", selected_mood)

    # Display recommendations
    display_recommendations(selected_mood)

    # Positive mood suggestions
    if selected_mood in positive_mood_suggestions:

        print("\nFeeling like changing your mood?")

        suggestions = positive_mood_suggestions[selected_mood]

        for i in range(len(suggestions)):
            print("[" + str(i + 1) + "] " + suggestions[i])

        # Stay option
        stay_choice = len(suggestions) + 1

        print("[" + str(stay_choice) + "] Stay with my current mood")


        while True:
            change_choice = input("\nChoose an option: ").strip()

            if change_choice.isdigit():

                change_choice = int(change_choice)

                # User chooses a suggested mood
                if 1 <= change_choice <= len(suggestions):

                    new_mood = suggestions[change_choice - 1]

                    print("\nYour new mood:", new_mood)

                    display_recommendations(new_mood)
                    break

                # User chooses to stay
                elif change_choice == stay_choice:
                    print("\nContinue enjoying your current mood!")
                    break

            print("Invalid choice! Please select a valid option.")
