
"""
MOODIFY - Update Song
"""

import os
import textwrap

from shared import ask_text, ask_number, read_lines, write_lines

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

# File locations
song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")

# Display settings
CARD_WIDTH = 46
MENU_WIDTH = 31

WIDTH = 120
BOX_WIDTH = 80


# ==========================================
# STEP HEADER
# ==========================================

def step_header(number, total, title):

    print()

    border = "╔" + "═" * BOX_WIDTH + "╗"
    bottom = "╚" + "═" * BOX_WIDTH + "╝"

    heading = "♪ STEP " + str(number) + " of " + str(total) + " : " + title

    print(border.center(WIDTH))
    print(("║" + heading.center(BOX_WIDTH) + "║").center(WIDTH))
    print(bottom.center(WIDTH))
    print()

# ==========================================
# LOAD PLAYLISTS
# ==========================================

def load_playlists():

    lines = read_lines(playlist_file, missing_ok=True)

    if lines is None:
        return None

    playlists = []

    for line in lines:
        data = line.strip().split(",")

        if len(data) >= 2 and data[0] != "Playlist ID":
            playlists.append(data)

    return playlists


# ==========================================
# LOAD SONG RECORDS
# ==========================================

def load_records():

    lines = read_lines(song_file)

    if lines is None:
        return None

    records = []
    inside_comment = False

    for line in lines:

        stripped_line = line.strip()

        # Detect comment sections
        if '"""' in stripped_line:
            records.append(line)
            inside_comment = not inside_comment
            continue

        # Preserve comments and empty lines
        if inside_comment or stripped_line == "":
            records.append(line)
            continue

        data = stripped_line.split(",")

        if len(data) == 6:
            records.append(data)

        else:
            print("\n✘ Invalid song record found. Preserving original line.")
            records.append(line)

    return records

# ==========================================
# SAVE SONG RECORDS
# ==========================================

def save_records(records):

    lines = []

    for record in records:

        if isinstance(record, list):
            lines.append(",".join(record) + "\n")

        else:
            lines.append(record)

    return write_lines(song_file, lines)

# ==========================================
# GET PLAYLIST NAME
# ==========================================

def get_playlist_name(playlist_id, playlists):

    if playlist_id == "None":
        return "None"

    for playlist in playlists:

        if playlist[0] == playlist_id:
            return playlist[1]

    return "Unknown"

# ASK WHETHER TO UPDATE ANOTHER SONG
def ask_update_another():

    while True:

        again = input(
            "\nDo you want to update another song? (Y/N): "
        ).strip().upper()

        if again in ["Y", "N"]:
            break

        print("\n✘ Invalid input! Please enter Y or N.")

    # Continue updating songs
    if again == "Y":
        return True

    # Return to Main Menu
    else:
        print("\nReturning to Main Menu...")
        return False
    
# ==========================================
# STEP 1: DISPLAY PLAYLIST LIST
# ==========================================


def show_playlist_list(playlists, last_option_text):

    border = "╔" + "═" * BOX_WIDTH + "╗"
    middle = "╠" + "═" * BOX_WIDTH + "╣"
    bottom = "╚" + "═" * BOX_WIDTH + "╝"

    print()

    # STEP 1 heading
    print(border.center(WIDTH))

    heading = "♪ STEP 1 of 3 : Choose Playlist"

    print(
        ("║" + heading.center(BOX_WIDTH) + "║").center(WIDTH)
    )

    print(middle.center(WIDTH))

    # Available playlists heading
    heading = "AVAILABLE PLAYLISTS"

    print(
        ("║" + heading.center(BOX_WIDTH) + "║").center(WIDTH)
    )

    print(middle.center(WIDTH))

    # Display playlist options
    for i in range(len(playlists)):

        option = "[" + str(i + 1) + "] " + playlists[i][1]

        row = "║  " + option.ljust(BOX_WIDTH - 2) + "║"

        print(row.center(WIDTH))

    # Last option
    option = "[" + str(len(playlists) + 1) + "] " + last_option_text

    row = "║  " + option.ljust(BOX_WIDTH - 2) + "║"

    print(row.center(WIDTH))

    # Bottom border
    print(bottom.center(WIDTH))
    print()



# ==========================================
# STEP 2: DISPLAY SONG TABLE
# ==========================================

def show_song_table(songs, playlist_name):

    widths = [3, 7, 22, 15, 12]

    headers = ["#", "ID", "Title", "Artist", "Genre"]

    # Outer frame
    border = "╔" + "═" * BOX_WIDTH + "╗"
    middle = "╠" + "═" * BOX_WIDTH + "╣"
    bottom = "╚" + "═" * BOX_WIDTH + "╝"

    # Display text inside outer frame
    def outer_row(text):

        print(
            ("║" + text.center(BOX_WIDTH) + "║").center(WIDTH)
        )

    # Create inner table border
    def table_border(left, mid, right):

        parts = []

        for w in widths:
            parts.append("─" * (w + 2))

        return left + mid.join(parts) + right

    # Create inner table row
    def table_row(cells):

        parts = []

        for i in range(len(cells)):

            parts.append(
                " " + cells[i][:widths[i]].ljust(widths[i]) + " "
            )

        return "│" + "│".join(parts) + "│"

    # Display outer top border
    print()
    print(border.center(WIDTH))

    # Display STEP 2 heading
    outer_row("♪ STEP 2 of 3 : Choose Song")

    print(middle.center(WIDTH))

    # Display playlist name
    outer_row("Playlist: " + playlist_name)

    print(middle.center(WIDTH))

    # Display table top border
    table_top = table_border("┌", "┬", "┐")

    print(
        ("║" + table_top.center(BOX_WIDTH) + "║").center(WIDTH)
    )

    # Display table headings
    print(
        ("║" + table_row(headers).center(BOX_WIDTH) + "║").center(WIDTH)
    )

    # Display table divider
    table_middle = table_border("├", "┼", "┤")

    print(
        ("║" + table_middle.center(BOX_WIDTH) + "║").center(WIDTH)
    )

    # Display song records
    number = 1

    for song in songs:

        song_row = table_row([
            str(number),
            song[0],
            song[1],
            song[2],
            song[3]
        ])

        print(
            ("║" + song_row.center(BOX_WIDTH) + "║").center(WIDTH)
        )

        number += 1

    # Display table bottom border
    table_bottom = table_border("└", "┴", "┘")

    print(
        ("║" + table_bottom.center(BOX_WIDTH) + "║").center(WIDTH)
    )

    # Display total songs
    outer_row("Total songs: " + str(len(songs)))

    # Display outer bottom border
    print(bottom.center(WIDTH))
    print()


# ==========================================
# STEP 3: DISPLAY SONG CARD
# ==========================================

def card_line(text):

    print(
        ("║ " + text.ljust(CARD_WIDTH - 2) + " ║").center(WIDTH)
    )


def card_row(label, value):

    prefix = label.ljust(8) + ": "

    lines = textwrap.wrap(
        str(value),
        CARD_WIDTH - 2 - len(prefix)
    )

    if len(lines) == 0:
        lines = [""]

    card_line(prefix + lines[0])

    for extra in lines[1:]:

        card_line(" " * len(prefix) + extra)


def show_song_card(song, playlists):

    print()

    # Top border
    print(("╔" + "═" * CARD_WIDTH + "╗").center(WIDTH))

    # STEP 3 heading (CENTER)
    heading = "♪ STEP 3 of 3 : Edit Song"

    print(
        ("║" + heading.center(CARD_WIDTH) + "║").center(WIDTH)
    )

    print(("╠" + "═" * CARD_WIDTH + "╣").center(WIDTH))

    # CURRENT SONG heading (CENTER)
    heading = "♫ CURRENT SONG"

    print(
        ("║" + heading.center(CARD_WIDTH) + "║").center(WIDTH)
    )

    print(("╠" + "═" * CARD_WIDTH + "╣").center(WIDTH))

    # Song information (LEFT-ALIGNED)
    card_row("ID", song[0])
    card_row("Title", song[1])
    card_row("Artist", song[2])
    card_row("Genre", song[3])

    card_row(
        "Playlist",
        get_playlist_name(song[4], playlists)
    )

    # Bottom border
    print(("╚" + "═" * CARD_WIDTH + "╝").center(WIDTH))

# ==========================================
# DISPLAY EDIT MENU
# ==========================================

def show_edit_menu():

    options = [
        "[1] Title",
        "[2] Artist",
        "[3] Genre",
        "[4] Playlist",
        "[5] Done"
    ]

    print()

    # Top border
    print(("┌" + "─" * MENU_WIDTH + "┐").center(WIDTH))

    # Heading
    print(
        ("│" + "  What do you want to change?".ljust(MENU_WIDTH) + "│").center(WIDTH)
    )

    # Middle border
    print(("├" + "─" * MENU_WIDTH + "┤").center(WIDTH))

    # Menu options
    for option in options:

        print(
            ("│" + ("  " + option).ljust(MENU_WIDTH) + "│").center(WIDTH)
        )

    # Bottom border
    print(("└" + "─" * MENU_WIDTH + "┘").center(WIDTH))


# ==========================================
# UPDATE SONG
# ==========================================

def update_song_once():

    print()

    print("=" * 51 + " ✎ UPDATE SONG ✎ " + "=" * 51)

    # Check whether the song file exists
    if not os.path.exists(song_file):

        print("\n✘ No songs available.")
        return

    playlists = load_playlists()
    records = load_records()

    if playlists is None or records is None:
        return

    # --------------------------------------
    # STEP 1: CHOOSE PLAYLIST
    # --------------------------------------

    # STEP 1: Choose playlist
    show_playlist_list(
        playlists,
        "Unassigned songs (no playlist)"
    )

    selected_number = ask_number(
        "\nEnter playlist number: ",
        1,
        len(playlists) + 1
    )

    if selected_number == len(playlists) + 1:

        playlist_id = "None"
        playlist_name = "Unassigned songs"

    else:

        playlist_id = playlists[selected_number - 1][0]

        playlist_name = playlists[selected_number - 1][1]

    print("✔ Playlist selected:", playlist_name)

    # --------------------------------------
    # FIND SONGS IN SELECTED PLAYLIST
    # --------------------------------------

    found_songs = []

    for record in records:

        if isinstance(record, list) and record[4] == playlist_id:

            found_songs.append(record)

    if len(found_songs) == 0:

        print("\n✘ No songs found in this playlist.")
        return

    # Sort songs alphabetically by title
    found_songs.sort(key=lambda song: song[1].lower())

    # --------------------------------------
    # STEP 2: CHOOSE SONG
    # --------------------------------------

    show_song_table(found_songs, playlist_name)

    song_number = ask_number(
        "\nEnter song number to update: ",
        1,
        len(found_songs)
    )

    # Get selected song
    selected_song = found_songs[song_number - 1]

    # --------------------------------------
    # STEP 3: EDIT SONG
    # --------------------------------------


    while True:

        show_song_card(selected_song, playlists)

        show_edit_menu()

        choice = input("Enter your choice: ").strip()

        # OPTION 1: UPDATE SONG TITLE
        if choice == "1":

            old_title = selected_song[1]
            
            selected_song[1] = ask_text("song title")

            if not save_records(records):
                selected_song[1] = old_title
                return

            print("\n✔ Song title updated successfully!")

        # OPTION 2: UPDATE ARTIST
        elif choice == "2":

            old_artist = selected_song[2]
            
            selected_song[2] = ask_text("artist")

            if not save_records(records):
                selected_song[2] = old_artist
                return

            print("\n✔ Artist updated successfully!")

        # OPTION 3: UPDATE GENRE
        elif choice == "3":

            old_genre = selected_song[3]
            selected_song[3] = ask_text("genre")

            if not save_records(records):
                selected_song[3] = old_genre
                return

            print("\n✔ Genre updated successfully!")

        # OPTION 4: CHANGE PLAYLIST
        elif choice == "4":

            print()

            show_playlist_list(
                playlists,
                "No playlist (remove from playlist)"
            )

            new_number = ask_number(
                "\nEnter new playlist number: ",
                1,
                len(playlists) + 1
            )

            # Save original playlist ID
            old_playlist = selected_song[4]
            
            if new_number == len(playlists) + 1:

                selected_song[4] = "None"

                new_name = "None"

            else:
                
                selected_song[4] = playlists[new_number - 1][0]

                new_name = playlists[new_number - 1][1]

            if not save_records(records):
                selected_song[4] = old_playlist
                return

            print("\n✔ Playlist changed successfully!")

            print("  Song         :", selected_song[1])

            print("  New Playlist :", new_name)

        # OPTION 5: BACK TO MAIN MENU
        elif choice == "5":

            print()

            print("♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫")

            print("✔ All changes saved!")

            print("♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫")

            print("\nUpdate session completed!")

            return

        else:

            print("\n✘ Invalid choice. Please choose 1 to 5.")

# ==========================================
# UPDATE ANOTHER SONG
# ==========================================

def update_song():

    while True:

        # Run update song process
        update_song_once()

        # Ask whether user wants to update another song
        if ask_update_another():
            continue
        else:
            return

# ==========================================
# START UPDATE SONG
# ==========================================

if __name__ == "__main__":

    update_song()
