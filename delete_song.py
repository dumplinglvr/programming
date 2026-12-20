"""
MOODIFY - Delete Song
"""

import os
import textwrap

from shared import ask_yes_no, read_lines, write_transaction

# Terminal design width
WIDTH = 120

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

# File locations
song_file = os.path.join(folder, "songs.txt")
listening_file = os.path.join(folder, "listening.txt")
battle_score_file = os.path.join(folder, "battle_scores.txt")

# DISPLAY CARD LINE
def card_line(text, card_width):

    lines = textwrap.wrap(str(text), card_width) or [""]

    for line in lines:
        print(("║" + line.ljust(card_width) + "║").center(WIDTH))


# GET CARD WIDTH
def get_card_width(information, heading):

    longest = max(
        [len(str(text)) for text in information] + [len(heading)]
    )

    return min(max(30, longest), WIDTH - 4)


# DISPLAY CARD
def show_card(heading, information):

    card_width = get_card_width(information, heading)

    print()
    print(("╔" + "═" * card_width + "╗").center(WIDTH))
    print(("║" + heading.center(card_width) + "║").center(WIDTH))
    print(("╠" + "═" * card_width + "╣").center(WIDTH))

    for text in information:
        card_line(text, card_width)

    print(("╚" + "═" * card_width + "╝").center(WIDTH))
    print()

# ASK WHETHER TO DELETE ANOTHER SONG
def ask_delete_another():

    if ask_yes_no("\nDo you want to delete another song? (Y/N): "):
        return True

    print("\nReturning to Main Menu...")
    return False
    
# REMOVE RECORDS USING SONG ID
def remove_song_records(records, song_id):

    remaining_records = []
    removed_count = 0

    for line in records:

        if not line.strip():
            remaining_records.append(line)
            continue

        data = line.strip().split(",")

        if data[0].strip().upper() == song_id:
            removed_count += 1

        else:
            remaining_records.append(line)

    return remaining_records, removed_count


# DELETE SONG
def delete_song():

    while True:

        print()
        print(
            ("=" * 51 + " ✖ DELETE SONG ✖ " + "=" * 51)
        )

        # Check whether songs.txt exists
        if not os.path.exists(song_file):

            print("\n✘ Song file not found!")

            if ask_delete_another():
                continue
            else:
                return

        # Read all songs
        try:

            with open(song_file, "r", encoding="utf-8") as file:
                songs = file.readlines()

        except OSError:

            print("\n✘ Unable to read songs.txt!")

            if ask_delete_another():
                continue
            else:
                return

        # Store available songs
        available_songs = []

        for line in songs:

            if not line.strip():
                continue

            data = line.strip().split(",")

            # Skip header
            if data[0].strip().upper() in ["SONG ID", "SONGID"]:
                continue

            if len(data) >= 5:
                available_songs.append((line, data))

        # Check whether songs are available
        if not available_songs:

            print("\n✘ No songs available!")

            if ask_delete_another():
                continue
            else:
                return

        # Display available songs
        song_information = []

        for number, (line, data) in enumerate(
            available_songs, start=1
        ):

            song_title = data[1].strip()
            artist = data[2].strip()

            song_name = f"[{number}] {song_title} · {artist}"

            song_information.append(song_name)

        # Display available songs
        print()
        box_width = 35

        print(("┌" + "─" * box_width + "┐").center(WIDTH))
        print(("│" + "Available Songs".center(box_width) + "│").center(WIDTH))
        print(("├" + "─" * box_width + "┤").center(WIDTH))

        for song_name in song_information:

            song_lines = textwrap.wrap(song_name, box_width) or [""]

            for line in song_lines:
                row = "│" + line.ljust(box_width) + "│"
                print(row.center(WIDTH))

        print(("└" + "─" * box_width + "┘").center(WIDTH))
        
        # Ask user to select a song number
        choice = input("\nEnter song number: ").strip()

        # Validate song selection
        if not choice.isdigit():

            print("\n✘ Invalid selection. Please enter a valid song number.")

            if ask_delete_another():
                continue
            else:
                return

        song_number = int(choice)

        if song_number < 1 or song_number > len(available_songs):

            print("\n✘ Song not found!")

            if ask_delete_another():
                continue
            else:
                return
            
        # Get selected song information
        selected_song = available_songs[song_number - 1]
        selected_data = selected_song[1]

        song_id = selected_data[0].strip().upper()
        song_title = selected_data[1].strip()
        artist = selected_data[2].strip()
        genre = selected_data[3].strip()

        # Display selected song
        selected_information = [
            "Song ID : " + song_id,
            "Title   : " + song_title,
            "Artist  : " + artist,
            "Genre   : " + genre
        ]

        show_card("♫ SELECTED SONG", selected_information)

        # Confirm deletion
        while True:

            confirm = input(
                "\nDo you want to delete this song? (Y/N): "
            ).strip().upper()

            if confirm in ["Y", "N"]:
                break

            print("\n✘ Invalid input! Please enter Y or N.")

        # Cancel deletion
        if confirm == "N":

            show_card(
                "DELETION CANCELLED",
                [
                    "Song: " + song_title,
                    "No changes were made.",
                ]
            )

            if ask_delete_another():
                continue
            else:
                return

        # Remove selected song
        remaining_songs, removed_song_count = remove_song_records(
            songs, song_id
        )

        # Prepare files for deletion
        transaction_records = [
            (song_file, remaining_songs)
        ]

        # Remove related listening records
        listening_status = ""

        if os.path.exists(listening_file):

            listening_records = read_lines(listening_file)

            if listening_records is None:

                show_card(
                    "✘ DELETE FAILED",
                    ["Unable to read listening.txt."]
                )

                if ask_delete_another():
                    continue
                else:
                    return

            remaining_records, removed_record_count = (
                remove_song_records(listening_records, song_id)
            )

            transaction_records.append(
                (listening_file, remaining_records)
            )

            listening_status = (
                f"Listening records removed: {removed_record_count}"
            )

        else:

            listening_status = "Listening file not found."

        # Remove related battle score records
        battle_status = ""

        if os.path.exists(battle_score_file):

            battle_records = read_lines(battle_score_file)

            if battle_records is None:

                show_card(
                    "✘ DELETE FAILED",
                    ["Unable to read battle_scores.txt."]
                )

                if ask_delete_another():
                    continue
                else:
                    return

            remaining_battle_records, removed_battle_count = (
                remove_song_records(battle_records, song_id)
            )

            transaction_records.append(
                (battle_score_file, remaining_battle_records)
            )

            battle_status = (
                f"Battle score records removed: {removed_battle_count}"
            )

        else:

            battle_status = "Battle score file not found."

        # Save all changes as one transaction
        if write_transaction(transaction_records):

            # Display successful deletion
            show_card(
                "♫ SONG DELETED SUCCESSFULLY",
                [
                    "Song ID   : " + song_id,
                    "Title     : " + song_title,
                    "Artist    : " + artist,
                    f"Song records removed: {removed_song_count}",
                    listening_status,
                    battle_status
                ]
            )

        else:

            # Display failed deletion
            show_card(
                "✘ DELETE FAILED",
                [
                    "Unable to complete the deletion.",
                    "Original files were restored where possible.",
                    "Please check file permissions."
                ]
            )

        # Ask whether user wants to delete another song
        if ask_delete_another():
            continue
        else:
            return

# RUN DELETE SONG
if __name__ == "__main__":
    delete_song()
