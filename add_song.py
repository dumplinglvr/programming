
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
        print("=" * 15 + " ♫ ADD NEW SONG ♫ " + "=" * 15)
        print()

        # Get song details
        song_title = input("Enter song title: ").strip()

        while song_title == "":
            print("Song title cannot be empty!")
            song_title = input("Enter song title: ").strip()
            
        artist = input("Enter artist: ").strip()

        while artist == "":
            print("Artist name cannot be empty!")
            artist = input("Enter artist: ").strip()
            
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

                print("\nAvailable Playlists:")

                for playlist in playlist_list:
                    data = playlist.strip().split(",")

                    if len(data) >= 2:
                        print(data[0], "-", data[1])

                selected_id = input("\nEnter playlist ID: ").strip().upper()

                found = False

                for playlist in playlist_list:
                    data = playlist.strip().split(",")

                    if len(data) >= 2 and data[0] == selected_id:
                        playlist_id = selected_id
                        found = True
                        break

                if not found:
                    print("Playlist not found. Song will be left unassigned.")

            else:
                print("No playlists available.")

        # OPTION 2: Create new playlist
        elif choice == "2":

            playlist_name = input("Enter playlist name: ").strip()

            # Check playlist name
            while playlist_name == "":
                print("Playlist name cannot be empty!")
                playlist_name = input("Enter playlist name: ").strip()

            # Check duplicate name
            duplicate = False

            if os.path.exists(playlist_file):
                with open(playlist_file, "r") as file:
                    for line in file:
                        data = line.strip().split(",")

                        if len(data) >= 2 and data[1].lower() == playlist_name.lower():
                            duplicate = True
                            break

            while duplicate:
                print("Playlist name already exists!")
                playlist_name = input("Enter another playlist name: ").strip()

                duplicate = False

                if os.path.exists(playlist_file):
                    with open(playlist_file, "r") as file:
                        for line in file:
                            data = line.strip().split(",")

                            if len(data) >= 2 and data[1].lower() == playlist_name.lower():
                                duplicate = True
                                break

            # Generate playlist ID
            total_playlists = 0

            if os.path.exists(playlist_file):
                with open(playlist_file, "r") as file:
                    for line in file:
                        if line.strip():
                            total_playlists += 1

            playlist_id = "P" + str(total_playlists + 1).zfill(3)

            # Save playlist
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
