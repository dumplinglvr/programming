"""
MOODIFY - Add New Song

"""

import os

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")

CARD_WIDTH = 46

print("Listening file location:", listening_file)

def step_header(number, total, title):
    print()
    print("♪ STEP " + str(number) + " of " + str(total) + " : " + title)
    print("-" * 40)


def ask_text(label):
    # Ask for text that cannot be empty or contain commas
    value = input("Enter " + label + ": ").strip().title()

    while value == "" or "," in value:
        print("✘", label.capitalize(), "cannot be empty or contain commas!")
        value = input("Enter " + label + ": ").strip().title()

    return value


def ask_yes_no(prompt):
    # Keep asking until the user types Y or N. Returns True for Y
    answer = input(prompt).strip().upper()

    while answer not in ["Y", "N"]:
        print("✘ Please enter Y or N.")
        answer = input(prompt).strip().upper()

    return answer == "Y"


def get_next_id(file_path, prefix):
    # Return the next ID (e.g. S004 or P003) by finding the highest one in the file
    highest = 0

    if os.path.exists(file_path):
        with open(file_path, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) >= 1 and data[0].startswith(prefix):
                    number = data[0][1:]

                    if number.isdigit() and int(number) > highest:
                        highest = int(number)

    return prefix + str(highest + 1).zfill(3)


def playlist_name_exists(name):
    # Check whether a playlist name is already used (not case sensitive)
    if os.path.exists(playlist_file):
        with open(playlist_file, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) >= 2 and data[1].lower() == name.lower():
                    return True

    return False

def select_song_mood():

    print("\nSelect the mood of this song:")
    print("[1] 🌞 Happy")
    print("[2] 😭 Sad")
    print("[3] 🌙 Relaxed")
    print("[4] 🔥 Energetic")
    print("[5] 📚 Focused")
    print("[6] 💔 Heartbroken")
    print("[7] 💭 Other Mood")

    moods = {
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

    while True:
        choice = input("\nEnter song mood (1-7): ").strip()

        if choice in moods:
            return moods[choice]

        elif choice == "7":

            print("Select your mood:")
            print("[1] 😰 Anxious")
            print("[2] 😴 Sleepy")
            print("[3] 😫 Stressed")
            print("[4] 😐 Bored")
            print("[5] 💪 Motivated")
            print("[6] 🤩 Excited")

            while True:
                other_choice = input("\nEnter mood choice (1-6): ").strip()

                if other_choice in other_moods:
                    return other_moods[other_choice]

                print("✘ Invalid choice! Please select 1-6.")

        else:
            print("✘ Invalid choice! Please select 1-7.")

def select_playlist_type():

    print("\nSelect your playlist type:")
    print("[1] 📚 Study")
    print("[2] 💪 Workout")
    print("[3] 🌙 Chill")
    print("[4] 🚗 Road Trip")
    print("[5] 🎉 Party")
    print("[6] 😴 Sleep")
    print("[7] Other")

    playlist_types = {
        "1": "Study",
        "2": "Workout",
        "3": "Chill",
        "4": "Road Trip",
        "5": "Party",
        "6": "Sleep"
    }

    while True:
        choice = input("\nEnter playlist type (1-7): ").strip()

        if choice in playlist_types:
            return playlist_types[choice]

        elif choice == "7":
            return ask_text("playlist type")

        else:
            print("✘ Invalid choice! Please select 1-7.")
            
def card_line(text):
    print("║ " + text.ljust(CARD_WIDTH - 2) + " ║")


def show_song_card(song_id, song_title, artist, genre, playlist_name, playlist_type, song_mood):
    print()
    print("╔" + "═" * CARD_WIDTH + "╗")
    card_line("♫ NEW SONG PREVIEW")
    print("╠" + "═" * CARD_WIDTH + "╣")
    card_line("ID           : " + song_id)
    card_line("Title        : " + song_title)
    card_line("Artist       : " + artist)
    card_line("Genre        : " + genre)
    card_line("Playlist     : " + playlist_name)
    card_line("Playlist Type: " + playlist_type)
    card_line("Song Mood    : " + song_mood)
    print("╚" + "═" * CARD_WIDTH + "╝")


def show_playlist_menu():
    print("┌─────────────────────────────┐")
    print("│  Add to a playlist?         │")
    print("├─────────────────────────────┤")
    print("│  [1] Existing playlist      │")
    print("│  [2] New playlist           │")
    print("│  [3] Skip for now           │")
    print("└─────────────────────────────┘")


# ---------- ADD NEW SONG ----------

def add_song():

    while True:

        print()
        print("=" * 51 + " ♫ ADD NEW SONG ♫ " + "=" * 51)

        # STEP 1: Song details
        step_header(1, 4, "Song Details")

        song_title = ask_text("song title")
        artist = ask_text("artist")
        genre = ask_text("genre")

        song_id = get_next_id(song_file, "S")

        # STEP 2: Song mood
        step_header(2, 4, "Song Mood")

        song_mood = select_song_mood()

        print("✔ Song mood:", song_mood)


        # STEP 3: Playlist
        step_header(3, 4, "Playlist")
        show_playlist_menu()

        choice = input("Enter your choice: ").strip()

        while choice not in ["1", "2", "3"]:
            print("✘ Invalid choice! Please choose 1, 2 or 3.")
            choice = input("Enter your choice: ").strip()

        # Defaults (song has no playlist)
        playlist_id = "None"
        playlist_name = "None"
        playlist_type = "None"
        new_playlist_line = ""   # only saved if the user confirms the song

        # OPTION 1: Existing playlist
        if choice == "1":

            valid_playlists = []

            if os.path.exists(playlist_file):
                with open(playlist_file, "r") as file:
                    for line in file:
                        data = line.strip().split(",")

                        if len(data) == 3 and data[0] != "Playlist ID":
                            valid_playlists.append(data)

            if len(valid_playlists) > 0:

                print("\nAvailable Playlists:")

                for i in range(len(valid_playlists)):
                    print("[" + str(i + 1) + "]", valid_playlists[i][1],
                          "(" + valid_playlists[i][2] + ")")

                selected_number = input("\nEnter playlist number: ").strip()

                while (not selected_number.isdigit()
                       or int(selected_number) < 1
                       or int(selected_number) > len(valid_playlists)):

                    print("✘ Invalid number. Please try again.")
                    selected_number = input("Enter playlist number: ").strip()

                selected = valid_playlists[int(selected_number) - 1]
                playlist_id = selected[0]
                playlist_name = selected[1]
                playlist_type = selected[2]

                print("✔ Playlist selected:", playlist_name)

            else:
                print("✘ No playlists yet, song will be saved without one.")

        # OPTION 2: Create new playlist
        elif choice == "2":

            playlist_name = input("Enter playlist name: ").strip().title()

            while (playlist_name == "" or "," in playlist_name
                   or playlist_name_exists(playlist_name)):

                if playlist_name == "" or "," in playlist_name:
                    print("✘ Playlist name cannot be empty or contain commas!")
                else:
                    print("✘ Playlist name already exists!")

                playlist_name = input("Enter playlist name: ").strip().title()

            # Select playlist type
            playlist_type = select_playlist_type()
        
            playlist_id = get_next_id(playlist_file, "P")

            # Prepare playlist record
            new_playlist_line = (
                playlist_id + "," +
                playlist_name + "," +
                playlist_type + "\n"
            )
            
            print("✔ New playlist ready:", playlist_name, "(" + playlist_id + ")")
            print("✔ Playlist type:", playlist_type)

        # OPTION 3: Skip playlist
        else:
            print("✔ Song will not be added to a playlist.")

        # STEP 3: Confirm
        step_header(4, 4, "Confirm")
        show_song_card(song_id, song_title, artist, genre, playlist_name, playlist_type, song_mood)

        if ask_yes_no("Save this song? (Y/N): "):

            # Save the new playlist (if one was created)
            if new_playlist_line != "":
                with open(playlist_file, "a") as file:
                    file.write(new_playlist_line)
    
            # Save song information
            with open(song_file, "a") as file:
                file.write(
                    song_id + "," +
                    song_title + "," +
                    artist + "," +
                    genre + "," +
                    playlist_id + "," +
                    song_mood + "\n"
                )
            # Save default listening activity
            with open(listening_file, "a") as file:
                file.write(song_id + ",0,0\n")
                
            print()
            print("♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫")
            print("✔ Added to your library!")
            print("♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫")

        else:
            print()
            print("✘ Song was not saved.")

        # Ask to add another song
        if not ask_yes_no("\nAdd another song? (Y/N): "):
            print("\nReturning to Main Menu...")
            break
