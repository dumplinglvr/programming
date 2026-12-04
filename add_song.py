"""
MOODIFY - Add New Song

"""

import os

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")

print("Listening file location:", listening_file)

# ADD NEW SONG
def add_song():

    while True:

        print()
        print("=" * 15 + " ♫ ADD NEW SONG ♫ " + "=" * 15)
        print()


        # Get song title and check for empty input or commas
        song_title = input("Enter song title: ").strip().title()

        while song_title == "" or "," in song_title:
            print("Song title cannot be empty or contain commas!")
            song_title = input("Enter song title: ").strip().title()

            

        # Get artist name and check for empty input or commas
        artist = input("Enter artist: ").strip().title()

        while artist == "" or "," in artist:
            print("Artist name cannot be empty or contain commas!")
            artist = input("Enter artist: ").strip().title()
            

        # Get genre and check for empty input or commas
        genre = input("Enter genre: ").strip().title()

        while genre == "" or "," in genre:
            print("Genre cannot be empty or contain commas!")
            genre = input("Enter genre: ").strip().title()

        # Generate song ID (start w 0 cuz no songID has been checked yet)
        highest_id = 0
        
        # Check whether the songs.txt already exists
        if os.path.exists(song_file):
            with open(song_file, "r") as file:
                for line in file:
                    data = line.strip().split(",")
                    #Check the record contains a songID
                    if len(data) >= 1 and data[0].startswith("S"):
                        number = int(data[0][1:])

                        if number > highest_id:
                            highest_id = number
                            
        # Add 1 to the highestID to generate a new unique songID and at least 3 digits
        song_id = "S" + str(highest_id + 1).zfill(3)

        
        # Choose playlist
        print()
        print("Do you want to add this song to a playlist?")
        print("[1] Add to existing playlist")
        print("[2] Create a new playlist")
        print("[3] Skip for now")


        # Get user's playlist choice
        choice = input("Enter your choice: ")

        # Repeat until the user enters a valid option
        while choice not in ["1", "2", "3"]:

            print("Invalid choice! Please choose 1, 2 or 3.")
            choice = input("Enter your choice: ")

        # Set the default playlist ID
        playlist_id = "None"
                                                               
        
        # OPTION 1: Existing playlist
        if choice == "1":

            if os.path.exists(playlist_file):

                with open(playlist_file, "r") as file:
                    playlist_list = file.readlines()

                # Display available playlists
                print("\nAvailable Playlists:")

                valid_playlists = []

                for playlist in playlist_list:
                    data = playlist.strip().split(",")

                    if len(data) >= 2:
                        valid_playlists.append(data)
                        print("[" + str(len(valid_playlists)) + "]", data[1])

                if len(valid_playlists) > 0:

                    # Ask user to choose a playlist
                    selected_number = input("\nEnter playlist number: ")

                    # Check the selected number
                    while (not selected_number.isdigit()
                           or int(selected_number) < 1
                           or int(selected_number) > len(valid_playlists)):

                        print("Invalid number. Please try again.")
                        selected_number = input("Enter playlist number: ")

                    # Get the selected playlist
                    data = valid_playlists[int(selected_number) - 1]

                    playlist_id = data[0]

                    print("Playlist selected:", data[1])

                else:
                    print("No playlists available.")

            else:
                print("No playlists available.")

        # OPTION 2: Create new playlist
        elif choice == "2":

            playlist_name = input("Enter playlist name: ").strip().title()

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
                playlist_name = input("Enter another playlist name: ").strip().title()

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

        #save default listening activity (0 plays and 0 activity)
        file = open(listening_file, "a")
        file.write(song_id + ",0,0\n")
        file.close()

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
