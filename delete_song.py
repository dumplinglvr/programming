
"""
MOODIFY - Delete Song
"""

import os

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

song_file = os.path.join(folder, "songs.txt")
listening_file = os.path.join(folder, "listening.txt")


# DELETE SONG
def delete_song():

    while True:

        print("\n========== DELETE SONG ==========\n")

        # Check whether songs.txt exists
        if not os.path.exists(song_file):
            print("Song file not found!")
            print("Returning to Main Menu...")
            return

        # Read all songs
        with open(song_file, "r", encoding="utf-8") as file:
            songs = file.readlines()

        # Store available songs
        available_songs = []

        for line in songs:

            if not line.strip():
                continue

            data = line.strip().split(",")

            # Skip header
            if data[0].strip().upper() == "SONG ID":
                continue

            if len(data) >= 5:
                available_songs.append((line, data))

        # Check whether songs are available
        if not available_songs:
            print("No songs available!")
            print("Returning to Main Menu...")
            return

        # Display available songs
        print("Available Songs:\n")

        for number, (line, data) in enumerate(available_songs, start=1):

            song_title = data[1].strip()
            artist = data[2].strip() if len(data) > 2 else ""

            print(f"[{number}] {song_title} - {artist}")

        # Ask user to select a song number
        choice = input("\nEnter song number: ").strip()

        # Validate song selection
        if not choice.isdigit():

            print("Invalid selection!")
            print("Returning to Main Menu...")
            return

        song_number = int(choice)

        if song_number < 1 or song_number > len(available_songs):

            print("Song not found!")
            print("Returning to Main Menu...")
            return

        # Get selected song information
        selected_song = available_songs[song_number - 1]
        selected_data = selected_song[1]

        song_id = selected_data[0].strip().upper()
        song_title = selected_data[1].strip()

        # Display selected song
        print("\nYou selected:", song_title)

        # Confirm deletion
        confirm = input(
            "\nDo you want to delete this song? (Y/N): "
        ).strip().upper()

        while confirm not in ["Y", "N"]:

            print("Invalid input! Please enter Y or N.")

            confirm = input(
                "Do you want to delete this song? (Y/N): "
            ).strip().upper()

        # Cancel deletion
        if confirm == "N":

            print("\nDeletion cancelled!")
            print("Returning to Main Menu...")
            return

        else:
        

            # Remove selected song
            remaining_songs = []

            for line in songs:

                data = line.strip().split(",")

                if data[0].strip().upper() != song_id:
                    remaining_songs.append(line)

            # Save updated songs.txt
            with open(song_file, "w", encoding="utf-8") as file:
                file.writelines(remaining_songs)

            print("\nSong deleted successfully!")

            # Remove related listening records
            if os.path.exists(listening_file):

                with open(listening_file, "r", encoding="utf-8") as file:
                    records = file.readlines()

                remaining_records = []

                for line in records:

                    data = line.strip().split(",")

                    if data[0].strip().upper() != song_id:
                        remaining_records.append(line)

                # Save updated listening records
                with open(listening_file, "w", encoding="utf-8") as file:
                    file.writelines(remaining_records)

                print("Listening records updated!")

            else:
                print("Warning: listening.txt not found!")

        # Ask whether user wants to delete another song
        again = input(
            "\nDo you want to delete another song? (Y/N): "
        ).strip().upper()

        while again not in ["Y", "N"]:

            print("Invalid input! Please enter Y or N.")

            again = input(
                "Do you want to delete another song? (Y/N): "
            ).strip().upper()

        # Continue deleting songs
        if again == "Y":
            continue

        # Return to Main Menu
        else:
            print("\nReturning to Main Menu...")
            return


if __name__ == "__main__":
    delete_song()
