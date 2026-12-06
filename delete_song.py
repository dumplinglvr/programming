"""
MOODIFY - Delete Song

"""

import os

folder = os.path.dirname(os.path.abspath(__file__))

song_file = os.path.join(folder, "songs.txt")
listening_file = os.path.join(folder, "listening.txt")


def delete_song():

    print("\n========== DELETE SONG ==========\n")

    if not os.path.exists(song_file):
        print("Song file not found!")
        return

    song_id = input("Enter Song ID To Delete: ").strip().upper()

    # Read songs
    with open(song_file, "r", encoding="utf-8") as file:
        songs = file.readlines()

    found = False

    # Find song
    for line in songs:
        data = line.strip().split(",")

        if len(data) == 5 and data[0].upper() == song_id:

            found = True

            print("\nSong found!")
            print("Title:", data[1])
            print("Artist:", data[2])
            print("Genre:", data[3])

            break

    if not found:
        print("Song ID not found!")
        return

    # Confirm deletion
    confirm = input("\nDelete this song? (Y/N): ").strip().upper()

    if confirm != "Y":
        print("Deletion cancelled!")
        return

    # Remove song
    remaining_songs = []

    for line in songs:
        data = line.strip().split(",")

        if data[0].upper() != song_id:
            remaining_songs.append(line)

    with open(song_file, "w", encoding="utf-8") as file:
        file.writelines(remaining_songs)

    print("Song deleted successfully!")

    # Remove listening records
    if os.path.exists(listening_file):

        with open(listening_file, "r", encoding="utf-8") as file:
            records = file.readlines()

        remaining_records = []

        for line in records:
            data = line.strip().split(",")

            if len(data) == 3 and data[0] != "Song ID":
                if data[0].upper() != song_id:
                    remaining_records.append(line)
            else:
                remaining_records.append(line)

        with open(listening_file, "w", encoding="utf-8") as file:
            file.writelines(remaining_records)

        print("Listening records updated!")

    print("Returning to Main Menu...")


if __name__ == "__main__":
    delete_song()
