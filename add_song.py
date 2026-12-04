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


def card_line(text):
    print("║ " + text.ljust(CARD_WIDTH - 2) + " ║")


def show_song_card(song_id, song_title, artist, genre, playlist_name):
    print()
    print("╔" + "═" * CARD_WIDTH + "╗")
    card_line("♫ NEW SONG PREVIEW")
    print("╠" + "═" * CARD_WIDTH + "╣")
    card_line("ID       : " + song_id)
    card_line("Title    : " + song_title)
    card_line("Artist   : " + artist)
    card_line("Genre    : " + genre)
    card_line("Playlist : " + playlist_name)
    print("╚" + "═" * CARD_WIDTH + "╝")


def show_playlist_menu():
    print("┌─────────────────────────────┐")
    print("│  Add to a playlist?         │")
    print("├─────────────────────────────┤")
    print("│  [1] Existing playlist      │")
    print("│  [2] New playlist           │")
    print("│  [3] Skip for now           │")
    print("└─────────────────────────────┘")


def show_no_playlist_menu():
    # Shown only when the user wants an existing playlist but none exist
    print()
    print("✘ No playlists available yet!")
    print()
    print("What would you like to do?")
    print()
    print("[1] Create a new playlist")
    print("[2] Save song without a playlist")
    print("[3] Cancel adding song")


# ---------- ADD NEW SONG ----------

def add_song():

    while True:

        print()
        print("=" * 31 + " ♫ ADD NEW SONG ♫ " + "=" * 31)

        # STEP 1: Song details
        step_header(1, 3, "Song Details")

        song_title = ask_text("song title")
        artist = ask_text("artist")
        genre = ask_text("genre")

        # Generate song ID
        song_id = get_next_id(song_file, "S")

        # STEP 2: Playlist
        step_header(2, 3, "Playlist")
        show_playlist_menu()

        choice = input("Enter your choice: ").strip()

        while choice not in ["1", "2", "3"]:
            print("✘ Invalid choice! Please choose 1, 2 or 3.")
            choice = input("Enter your choice: ").strip()

        # Defaults (song has no playlist)
        playlist_id = "None"
        playlist_name = "None"
        new_playlist_line = ""   # only saved if the user confirms the song
        cancelled = False        # becomes True if the user cancels adding the song

        # OPTION 1: Existing playlist
        if choice == "1":

            valid_playlists = []

            if os.path.exists(playlist_file):
                with open(playlist_file, "r") as file:
                    for line in file:
                        data = line.strip().split(",")

                        if len(data) >= 2 and data[0] != "Playlist ID":
                            valid_playlists.append(data)

            if len(valid_playlists) > 0:

                print("\nAvailable Playlists:")

                for i in range(len(valid_playlists)):
                    print("[" + str(i + 1) + "]", valid_playlists[i][1])

                selected_number = input("\nEnter playlist number: ")

                while (not selected_number.isdigit()
                       or int(selected_number) < 1
                       or int(selected_number) > len(valid_playlists)):

                    print("✘ Invalid number. Please try again.")
                    selected_number = input("Enter playlist number: ")

                selected = valid_playlists[int(selected_number) - 1]
                playlist_id = selected[0]
                playlist_name = selected[1]

                print("✔ Playlist selected:", playlist_name)

            else:
                # No playlists exist, so ask the user what to do
                show_no_playlist_menu()

                sub_choice = input("\nEnter your choice: ").strip()

                while sub_choice not in ["1", "2", "3"]:
                    print("✘ Invalid choice! Please choose 1, 2 or 3.")
                    sub_choice = input("Enter your choice: ").strip()

                if sub_choice == "1":
                    # Reuse the "create new playlist" code below
                    choice = "2"

                elif sub_choice == "2":
                    print("✔ Song will be saved without a playlist.")

                else:
                    cancelled = True

        # OPTION 2: Create new playlist
        if choice == "2":

            playlist_name = input("Enter playlist name: ").strip().title()

            while (playlist_name == "" or "," in playlist_name
                   or playlist_name_exists(playlist_name)):

                if playlist_name == "" or "," in playlist_name:
                    print("✘ Playlist name cannot be empty or contain commas!")
                else:
                    print("✘ Playlist name already exists!")

                playlist_name = input("Enter playlist name: ").strip().title()

            playlist_id = get_next_id(playlist_file, "P")
            new_playlist_line = playlist_id + "," + playlist_name + "\n"

            print("✔ New playlist ready:", playlist_name, "(" + playlist_id + ")")

        # OPTION 3: Skip playlist
        elif choice == "3":
            print("✔ Song will not be added to a playlist.")

        # If the user cancelled, skip saving and go to "Add another song?"
        if cancelled:
            print()
            print("✘ Adding song cancelled. Song was not saved.")

            if not ask_yes_no("\nAdd another song? (Y/N): "):
                print("\nReturning to Main Menu...")
                break

            continue

        # STEP 3: Confirm
        step_header(3, 3, "Confirm")
        show_song_card(song_id, song_title, artist, genre, playlist_name)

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
                    playlist_id + "\n"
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
