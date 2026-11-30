
"""
MOODIFY - Add New Song
"""

import os

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")


# ADD NEW SONG
def add_song():

    while True:

        print()
        print("========== ADD NEW SONG ==========")
        print()

        # Get song details
        song_title = input("Enter song title: ")
        artist = input("Enter artist: ")
        genre = input("Enter genre: ")

        # Generate song ID
        total_songs = 0

        if os.path.exists(song_file):
            with open(song_file, "r") as file:
                for line in file:
                    if line.strip():
                        total_songs += 1

        song_id = "S" + str(total_songs + 1).zfill(3)

        # Choose playlist
        print()
        print("Do you want to add this song to a playlist?")
        print("[1] Add to existing playlist")
        print("[2] Create a new playlist")
        print("[3] Skip for now")

        choice = input("Enter your choice: ")

        playlist_id = "None"

        # OPTION 1: Existing playlist
        if choice == "1":

            if os.path.exists(playlist_file):

                with open(playlist_file, "r") as file:
                    playlist_list = file.readlines()

                if len(playlist_list) > 0:

                    print("\nAvailable Playlists:")

                    for playlist in playlist_list:
                        data = playlist.strip().split(",")

                        if len(data) >= 2:
                            print(data[0], "-", data[1])

                    selected_id = input("\nEnter playlist ID: ")

                    for playlist in playlist_list:
                        data = playlist.strip().split(",")

                        if len(data) >= 2 and data[0] == selected_id:
                            playlist_id = selected_id
                            break

                    if playlist_id == "None":
                        print("Playlist not found.")

                else:
                    print("No playlists available.")

            else:
                print("No playlists available.")

        # OPTION 2: Create new playlist
        elif choice == "2":

            playlist_name = input("Enter playlist name: ")

            total_playlists = 0

            if os.path.exists(playlist_file):
                with open(playlist_file, "r") as file:
                    for line in file:
                        if line.strip():
                            total_playlists += 1

            playlist_id = "P" + str(total_playlists + 1).zfill(3)

            with open(playlist_file, "a") as file:
                file.write(playlist_id + "," + playlist_name + "\n")

            print("\nPlaylist created successfully!")
            print("Playlist ID:", playlist_id)

        # OPTION 3: Skip playlist
        elif choice == "3":
            print("\nSong will not be added to a playlist.")

        else:
            print("\nInvalid choice. Song will be left unassigned.")

        # Save song information
        with open(song_file, "a") as file:

            file.write(
                song_id + "," +
                song_title + "," +
                artist + "," +
                genre + "," +
                playlist_id + "\n"
            )

        print()
        print("Song added successfully!")
        print("Song ID:", song_id)

        # Ask to add another song
        again = input("\nAdd another song? (Y/N): ")

        if again.upper() == "Y":
            continue

        else:
            print("\nReturning to Main Menu...")
            break
