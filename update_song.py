"""
MOODIFY - Update Song
"""

import os

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

# File locations
song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")

CARD_WIDTH = 46
MENU_WIDTH = 31


def step_header(number, total, title):
    print()
    print("♪ STEP " + str(number) + " of " + str(total) + " : " + title)
    print("-" * 40)


def ask_text(label):
    # Ask for text that cannot be empty or contain commas
    value = input("Enter new " + label + ": ").strip().title()

    while value == "" or "," in value:
        print("✘", label.capitalize(), "cannot be empty or contain commas!")
        value = input("Enter new " + label + ": ").strip().title()

    return value


def ask_number(prompt, maximum):
    # Ask for a number from 1 to maximum and return it as an int
    value = input(prompt).strip()

    while not value.isdigit() or int(value) < 1 or int(value) > maximum:
        print("✘ Invalid choice. Please enter a number from 1 to " + str(maximum) + ".")
        value = input(prompt).strip()

    return int(value)


def load_playlists():
    # Return a list of [playlist_id, playlist_name]
    playlists = []

    if os.path.exists(playlist_file):
        with open(playlist_file, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) >= 2 and data[0] != "Playlist ID":
                    playlists.append(data)

    return playlists

def load_records():
    
    # Read songs.txt
    # Valid songs are stored as lists. Any other non-empty line is kept as
    # plain text so it is written back untouched (nothing gets deleted)
    
    records = []

    with open(song_file, "r") as file:
        for line in file:
            line = line.strip()

            if line == "":
                continue

            data = line.split(",")

            if len(data) >= 5:
                records.append(data)
            else:
                records.append(line)

    return records


def save_records(records):
    with open(song_file, "w") as file:
        for record in records:
            if isinstance(record, list):
                file.write(",".join(record) + "\n")
            else:
                file.write(record + "\n")


def get_playlist_name(playlist_id, playlists):
    if playlist_id == "None":
        return "None"

    for playlist in playlists:
        if playlist[0] == playlist_id:
            return playlist[1]

    return "Unknown"


def show_playlist_list(playlists, last_option_text):
    # Print the playlists plus one extra last option.
    for i in range(len(playlists)):
        print("[" + str(i + 1) + "] " + playlists[i][1])

    print("[" + str(len(playlists) + 1) + "] " + last_option_text)


def show_song_table(songs):
    widths = [3, 7, 22, 15, 12]
    headers = ["#", "ID", "Title", "Artist", "Genre"]

    def border(left, middle, right):
        parts = []
        for w in widths:
            parts.append("─" * (w + 2))
        print(left + middle.join(parts) + right)

    def row(cells):
        parts = []
        for i in range(len(cells)):
            parts.append(" " + cells[i][:widths[i]].ljust(widths[i]) + " ")
        print("│" + "│".join(parts) + "│")

    border("┌", "┬", "┐")
    row(headers)
    border("├", "┼", "┤")

    number = 1
    for song in songs:
        row([str(number), song[0], song[1], song[2], song[3]])
        number += 1

    border("└", "┴", "┘")
    print("Total songs:", len(songs))


def card_line(text):
    print("║ " + text.ljust(CARD_WIDTH - 2) + " ║")


def show_song_card(song, playlists):
    print()
    print("╔" + "═" * CARD_WIDTH + "╗")
    card_line("♫ CURRENT SONG")
    print("╠" + "═" * CARD_WIDTH + "╣")
    card_line("ID       : " + song[0])
    card_line("Title    : " + song[1])
    card_line("Artist   : " + song[2])
    card_line("Genre    : " + song[3])
    card_line("Playlist : " + get_playlist_name(song[4], playlists))
    print("╚" + "═" * CARD_WIDTH + "╝")


def show_edit_menu():
    options = [
        "[1] Title",
        "[2] Artist",
        "[3] Genre",
        "[4] Playlist",
        "[5] Done (Main Menu)"
    ]

    print()
    print("┌" + "─" * MENU_WIDTH + "┐")
    print("│" + "  What do you want to change?".ljust(MENU_WIDTH) + "│")
    print("├" + "─" * MENU_WIDTH + "┤")

    for option in options:
        print("│" + ("  " + option).ljust(MENU_WIDTH) + "│")

    print("└" + "─" * MENU_WIDTH + "┘")


# ---------- UPDATE SONG ----------

def update_song():

    print()
    print("=" * 31 + " ♫ UPDATE SONG ♫ " + "=" * 31)

    # Check whether the song file exists
    if not os.path.exists(song_file):
        print("\n✘ No songs available.")
        return

    playlists = load_playlists()
    records = load_records()


    # STEP 1: Choose playlist (repeat until the chosen playlist has songs)
    while True:

        step_header(1, 3, "Choose Playlist")

        show_playlist_list(playlists, "Unassigned songs (no playlist)")
        print("[" + str(len(playlists) + 2) + "] Back to Main Menu")

        selected_number = ask_number(
            "\nEnter playlist number: ", len(playlists) + 2
        )

        # Last option: Back to Main Menu
        if selected_number == len(playlists) + 2:
            print("\nReturning to Main Menu...")
            return

        # Get selected playlist information
        if selected_number == len(playlists) + 1:
            playlist_id = "None"
            playlist_name = "Unassigned songs"
        else:
            playlist_id = playlists[selected_number - 1][0]
            playlist_name = playlists[selected_number - 1][1]

        # Find songs in the selected playlist
        found_songs = []

        for record in records:
            if isinstance(record, list) and len(record) >= 5:
                if record[4] == playlist_id:
                    found_songs.append(record)

        # Check whether the selected playlist contains songs
        if len(found_songs) == 0:
            print("\n✘ No songs found in this playlist. Please choose another playlist.")

        else:
            print("\n✔ Playlist selected:", playlist_name)
            break

    # Sort songs alphabetically by title
    found_songs.sort(key=lambda song: song[1].lower())

    # STEP 2: Choose song
    step_header(2, 3, "Choose Song")
    print("Playlist:", playlist_name)

    show_song_table(found_songs)

    song_number = ask_number("\nEnter song number to update: ", len(found_songs))

    # This is the same list object that is inside "records",
    # so changing it here changes the record that gets saved.
    selected_song = found_songs[song_number - 1]

    # STEP 3: Edit song
    step_header(3, 3, "Edit Song")

    while True:

        show_song_card(selected_song, playlists)
        show_edit_menu()

        choice = input("Enter your choice: ").strip()

        # OPTION 1: Update song title
        if choice == "1":
            selected_song[1] = ask_text("song title")
            save_records(records)
            print("\n✔ Song title updated successfully!")

        # OPTION 2: Update artist
        elif choice == "2":
            selected_song[2] = ask_text("artist")
            save_records(records)
            print("\n✔ Artist updated successfully!")

        # OPTION 3: Update genre
        elif choice == "3":
            selected_song[3] = ask_text("genre")
            save_records(records)
            print("\n✔ Genre updated successfully!")

        # OPTION 4: Change playlist
        elif choice == "4":

            print()
            print("AVAILABLE PLAYLISTS")
            print()

            show_playlist_list(playlists, "No playlist (remove from playlist)")

            new_number = ask_number("\nEnter new playlist number: ", len(playlists) + 1)

            if new_number == len(playlists) + 1:
                selected_song[4] = "None"
                new_name = "None"
            else:
                selected_song[4] = playlists[new_number - 1][0]
                new_name = playlists[new_number - 1][1]

            save_records(records)

            print("\n✔ Playlist changed successfully!")
            print("  Song         :", selected_song[1])
            print("  New Playlist :", new_name)

        # OPTION 5: Back to main menu
        elif choice == "5":
            print()
            print("♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫")
            print("✔ All changes saved!")
            print("♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫")
            print("\nReturning to Main Menu...")
            return

        else:
            print("\n✘ Invalid choice. Please choose 1 to 5.")


# START UPDATE SONG
if __name__ == "__main__":
    update_song()
