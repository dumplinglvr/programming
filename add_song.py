
"""
MOODIFY - Add New Song
"""

import os
import textwrap
import unicodedata

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

# File locations
song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")

# Display settings
WIDTH = 120
BOX_WIDTH = 68
CARD_WIDTH = 68

def display_width(text):
    width = 0

    for char in text:
        if unicodedata.east_asian_width(char) in ["W", "F"]:
            width += 2
        else:
            width += 1

    return width


def pad_text(text, width):
    spaces = width - display_width(text)
    return text + " " * max(0, spaces)


# ==========================================
# DISPLAY STEP FRAME
# ==========================================

def step_header(number, title, description, options=None):

    print()

    border = "╔" + "═" * BOX_WIDTH + "╗"
    middle = "╠" + "═" * BOX_WIDTH + "╣"
    bottom = "╚" + "═" * BOX_WIDTH + "╝"

    print(border.center(WIDTH))

    heading = "♪ STEP " + str(number) + " of 4 : " + title
    print(("║" + heading.center(BOX_WIDTH) + "║").center(WIDTH))

    print(middle.center(WIDTH))

    print(("║" + description.center(BOX_WIDTH) + "║").center(WIDTH))

    if options is not None:

        print(middle.center(WIDTH))

        for option in options:

            row = " " + option
            print(("║" + pad_text(row, BOX_WIDTH) + "║").center(WIDTH))

    print(bottom.center(WIDTH))
    print()
    
# ==========================================
# INPUT VALIDATION
# ==========================================

def ask_text(label):

    value = input("Enter " + label + ": ").strip().title()

    while value == "" or "," in value:

        print("✘", label.capitalize(),
              "cannot be empty or contain commas!")

        value = input("Enter " + label + ": ").strip().title()

    return value


def ask_yes_no(prompt):

    answer = input(prompt).strip().upper()

    while answer not in ["Y", "N"]:

        print("✘ Please enter Y or N.")
        answer = input(prompt).strip().upper()

    return answer == "Y"


# ==========================================
# GENERATE NEXT ID
# ==========================================

def get_next_id(file_path, prefix):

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


# ==========================================
# CHECK DUPLICATE PLAYLIST NAME
# ==========================================

def playlist_name_exists(name):

    if os.path.exists(playlist_file):

        with open(playlist_file, "r") as file:

            for line in file:

                data = line.strip().split(",")

                if len(data) >= 2 and data[1].lower() == name.lower():
                    return True

    return False


# ==========================================
# STEP 2: SELECT SONG MOOD
# ==========================================

def select_song_mood():

    options = [
        "[1] 🌞 Happy",
        "[2] 😭 Sad",
        "[3] 🌙 Relaxed",
        "[4] 🔥 Energetic",
        "[5] 📚 Focused",
        "[6] 💔 Heartbroken",
        "[7] 💭 Other Mood"
    ]

    step_header(
        2,
        "Song Mood",
        "Select the mood that best describes the song.",
        options
    )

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

        choice = input("Enter song mood (1-7): ").strip()

        if choice in moods:
            return moods[choice]

        elif choice == "7":

            print()

            MENU_WIDTH = 31

            # Top border
            print(("┌" + "─" * MENU_WIDTH + "┐").center(WIDTH))

            # Heading
            print(
                ("│" + "          OTHER MOODS".ljust(MENU_WIDTH) + "│").center(WIDTH)
            )

            # Middle border
            print(("├" + "─" * MENU_WIDTH + "┤").center(WIDTH))

            # Display other mood options
            for number, mood in other_moods.items():

                option = "[" + number + "] " + mood

                print(
                    ("│" + ("  " + option).ljust(MENU_WIDTH) + "│").center(WIDTH)
                )

            # Bottom border
            print(("└" + "─" * MENU_WIDTH + "┘").center(WIDTH))

            # Ask user to select mood
            while True:

                other_choice = input("\nEnter mood choice (1-6): ").strip()

                if other_choice in other_moods:
                    return other_moods[other_choice]

                print("✘ Invalid choice! Please select 1-6.")

        else:
            print("✘ Invalid choice! Please select 1-7.")



# ==========================================
# SELECT PLAYLIST TYPE
# ==========================================

def select_playlist_type():

    print()

    border = "╔" + "═" * BOX_WIDTH + "╗"
    middle = "╠" + "═" * BOX_WIDTH + "╣"
    bottom = "╚" + "═" * BOX_WIDTH + "╝"

    # Display top border
    print(border.center(WIDTH))

    # Display heading
    heading = "SELECT YOUR PLAYLIST TYPE"
    print(("║" + heading.center(BOX_WIDTH) + "║").center(WIDTH))

    print(middle.center(WIDTH))

    # Display playlist type options
    options = [
        "[1] 📚 Study",
        "[2] 💪 Workout",
        "[3] 🌙 Chill",
        "[4] 🚗 Road Trip",
        "[5] 🎉 Party",
        "[6] 😴 Sleep",
        "[7] Other"
    ]

    for option in options:

        row = "║  " + pad_text(option, BOX_WIDTH - 2) + "║"

        print(row.center(WIDTH))

    # Display bottom border
    print(bottom.center(WIDTH))
    print()

    playlist_types = {
        "1": "Study",
        "2": "Workout",
        "3": "Chill",
        "4": "Road Trip",
        "5": "Party",
        "6": "Sleep"
    }

    while True:

        choice = input("Enter playlist type (1-7): ").strip()

        if choice in playlist_types:
            return playlist_types[choice]

        elif choice == "7":
            return ask_text("playlist type")

        else:
            print("✘ Invalid choice! Please select 1-7.")


# ==========================================
# DISPLAY SONG PREVIEW
# ==========================================

def card_line(text):

    print("║" + text.ljust(CARD_WIDTH) + "║")


def card_row(label, value):

    prefix = label.ljust(13) + ": "
    lines = textwrap.wrap(str(value), CARD_WIDTH - len(prefix))

    if len(lines) == 0:
        lines = [""]

    card_line(prefix + lines[0])

    for extra in lines[1:]:
        card_line(" " * len(prefix) + extra)


def show_song_card(song_id, song_title, artist, genre,
                   playlist_name, playlist_type, song_mood):

    print()
    print(("╔" + "═" * CARD_WIDTH + "╗").center(WIDTH))

    print(("║" + "♫ NEW SONG PREVIEW".center(CARD_WIDTH) + "║").center(WIDTH))

    print(("╠" + "═" * CARD_WIDTH + "╣").center(WIDTH))

    # Display song information
    print(("║" + ("ID: " + song_id).ljust(CARD_WIDTH) + "║").center(WIDTH))
    print(("║" + ("Title: " + song_title).ljust(CARD_WIDTH) + "║").center(WIDTH))
    print(("║" + ("Artist: " + artist).ljust(CARD_WIDTH) + "║").center(WIDTH))
    print(("║" + ("Genre: " + genre).ljust(CARD_WIDTH) + "║").center(WIDTH))
    print(("║" + ("Playlist: " + playlist_name).ljust(CARD_WIDTH) + "║").center(WIDTH))
    print(("║" + ("Playlist Type: " + playlist_type).ljust(CARD_WIDTH) + "║").center(WIDTH))
    print(("║" + ("Song Mood: " + song_mood).ljust(CARD_WIDTH) + "║").center(WIDTH))

    print(("╚" + "═" * CARD_WIDTH + "╝").center(WIDTH))
    print()


# ==========================================
# STEP 3: PLAYLIST MENU
# ==========================================

def show_playlist_menu():

    step_header(
        3,
        "Playlist",
        "Choose an existing playlist or create a new one.",
        [
            "[1] Existing playlist",
            "[2] New playlist",
            "[3] Skip for now"
        ]
    )

    # Ask user to select an option
    choice = input("Enter your choice: ").strip()

    # Validate user choice
    while choice not in ["1", "2", "3"]:

        print("✘ Invalid choice! Please choose 1, 2 or 3.")
        choice = input("Enter your choice: ").strip()

    return choice

# ==========================================
# ADD NEW SONG
# ==========================================

def add_song():

    while True:

        print()
        print("=" * 51 + " ♫ ADD NEW SONG ♫ " + "=" * 51)

        # ----------------------------------
        # STEP 1: SONG DETAILS
        # ----------------------------------

        step_header(
            1,
            "Song Details",
            "Enter the title, artist and genre of the song."
        )

        song_title = ask_text("song title")
        artist = ask_text("artist")
        genre = ask_text("genre")

        song_id = get_next_id(song_file, "S")

        # ----------------------------------
        # STEP 2: SONG MOOD
        # ----------------------------------

        song_mood = select_song_mood()

        print("✔ Song mood:", song_mood)

        # ----------------------------------
        # STEP 3: PLAYLIST
        # ----------------------------------

        choice = show_playlist_menu()

        # Default values if no playlist is selected
        playlist_id = "None"
        playlist_name = "None"
        playlist_type = "None"
        new_playlist_line = ""

        # OPTION 1: EXISTING PLAYLIST
        if choice == "1":

            valid_playlists = []

            if os.path.exists(playlist_file):

                with open(playlist_file, "r") as file:

                    for line in file:

                        data = line.strip().split(",")

                        if len(data) >= 2 and data[0] != "Playlist ID":

                            # Support playlist records with or without a type
                            if len(data) == 2:
                                data.append("Other")

                            valid_playlists.append(data)


            if len(valid_playlists) > 0:

                print()

                border = "╔" + "═" * BOX_WIDTH + "╗"
                middle = "╠" + "═" * BOX_WIDTH + "╣"
                bottom = "╚" + "═" * BOX_WIDTH + "╝"

                # Display top border
                print(border.center(WIDTH))

                # Display heading
                heading = "AVAILABLE PLAYLISTS"
                print(("║" + heading.center(BOX_WIDTH) + "║").center(WIDTH))

                print(middle.center(WIDTH))

                # Display each playlist
                for i, playlist in enumerate(valid_playlists):

                    playlist_text = (
                        "[" + str(i + 1) + "] " +
                        playlist[1] + " (" + playlist[2] + ")"
                    )

                    row = "║  " + pad_text(
                        playlist_text,
                        BOX_WIDTH - 2
                    ) + "║"

                    print(row.center(WIDTH))

                # Display bottom border
                print(bottom.center(WIDTH))
                print()

                # Ask user to select playlist
                selected_number = input(
                    "Enter playlist number: "
                ).strip()

                # Validate playlist number
                while (
                    not selected_number.isdigit()
                    or int(selected_number) < 1
                    or int(selected_number) > len(valid_playlists)
                ):

                    print("✘ Invalid number. Please try again.")

                    selected_number = input(
                        "Enter playlist number: "
                    ).strip()

                selected = valid_playlists[int(selected_number) - 1]

                playlist_id = selected[0]
                playlist_name = selected[1]
                playlist_type = selected[2]

                print("✔ Playlist selected:", playlist_name)

            else:
                print("✘ No playlists available. Song will be saved without a playlist.")

        # OPTION 2: CREATE NEW PLAYLIST
        elif choice == "2":

            playlist_name = input("Enter playlist name: ").strip().title()

            while (
                playlist_name == ""
                or "," in playlist_name
                or playlist_name_exists(playlist_name)
            ):

                if playlist_name == "" or "," in playlist_name:
                    print("✘ Playlist name cannot be empty or contain commas!")
                else:
                    print("✘ Playlist name already exists!")

                playlist_name = input("Enter playlist name: ").strip().title()

            playlist_type = select_playlist_type()

            playlist_id = get_next_id(playlist_file, "P")

            # Prepare playlist record
            new_playlist_line = (
                playlist_id + "," +
                playlist_name + "," +
                playlist_type + "\n"
            )

            print("\n✔ New playlist ready:", playlist_name)
            print("✔ Playlist type:", playlist_type)

        # OPTION 3: SKIP PLAYLIST
        else:

            print("✔ Song will not be added to a playlist.")

        # ----------------------------------
        # STEP 4: CONFIRMATION
        # ----------------------------------

        step_header(
            4,
            "Confirmation",
            "Review your song details before saving."
        )

        show_song_card(
            song_id,
            song_title,
            artist,
            genre,
            playlist_name,
            playlist_type,
            song_mood
        )

        if ask_yes_no("Save this song? (Y/N): "):

            # Save new playlist, if created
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
            print("✔ Song added to your library!")
            print("♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫")

        else:

            print()
            print("✘ Song was not saved.")

        # Ask whether user wants to add another song
        if not ask_yes_no("\nAdd another song? (Y/N): "):

            print("\nReturning to Main Menu...")
            break


# ==========================================
# START PROGRAM WHEN RUN DIRECTLY
# ==========================================

if __name__ == "__main__":
    add_song()
