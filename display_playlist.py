"""
MOODIFY - Display Playlist

"""
import os
WIDTH = 95

# get folder location
folder = os.path.dirname(os.path.abspath(__file__))

#file locations
song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")

#display playlist
def display_playlist():
    print()
    print("=" * 15 + " ≡ DISPLAY PLAYLIST ≡ " + "=" * 15)
    print()

    #read playlist from playlists.txt
    playlists = []

    if os.path.exists(playlist_file):
        with open(playlist_file, "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) == 3 and data[0] != "Playlist ID":
                    playlists.append(data)

    #check if there are any playlists
    if not playlists:
        print("\nNo playlists found.")
        input("\nPress Enter to return to the Main Menu")
        return

    #keep asking until user decides to go back to the main page
    while True:
        
        #display playlists
        print("\nAvailable Playlists:")

        #go through each playlist and display the name with a number
        number = 1
        for playlist in playlists:
            print("[" + str(number) + "]", playlist[1])
            number = number + 1

        #ask user to select a playlist
        user_input = input("\nEnter playlist number (or Enter to go back): ").strip()

        #back to main menu
        if user_input == "":
            print("\nReturning to Main Menu...")
            return

        #check if input is valid
        while True:
            if not user_input.isdigit():
                print("Invalid input. Please enter a number.")

            elif int(user_input) < 1 or int(user_input) > len(playlists):
                print("Invalid number. Please select a valid playlist number.")
                
            else:
                break
            
            user_input = input("Enter playlist number: ").strip()

        #get the selected playlist
        selected_playlist = playlists[int(user_input) - 1]
        playlist_id = selected_playlist[0]
        playlist_name = selected_playlist[1]

        #read listening records from listening.txt
        listening = {} #dictionary to store song ID, plays and rating

        if os.path.exists(listening_file):
            file = open(listening_file, "r")

            for line in file:
                data = line.strip().split(",")

                if len(data) == 3 and data[0] != "Song ID":
                    listening[data[0]] = [data[1], data[2]]

            file.close()

        # Create an empty list to store songs
        songs = []

        # Read songs from songs.txt
        file = open(song_file, "r")

        for line in file:
            data = line.strip().split(",")

            if len(data) == 6 and data[0] != "Song ID":
                if data[4] == playlist_id:
                    songs.append(data)

        file.close()

        #check if playlist has any songs
        if len(songs) == 0:
            print("\nNo songs found in the selected playlist.")
            continue

        # Get song title for sorting
        def get_title(song):
            return song[1].lower()

        # Sort songs alphabetically by title (ignore case)
        songs.sort(key=get_title)
        
        #display playlist information
        print()
        print("Playlist: " + playlist_name)
        print("-" * WIDTH)
        print("#".ljust(4) + "Title".ljust(25) + "Artist".ljust(17) + "Genre".ljust(10) + "Plays".ljust(8) + "Rating")
        print("-" * WIDTH)

        #display songs in the playlist + details
        number = 1

        for song in songs:
            song_id = song[0]
            title = song[1]
            artist = song[2]
            genre = song[3]

            #default: 0 plays and no rating
            plays = "0"
            rating = "0"

            #get plays and rating
            if song_id in listening:
                plays = listening[song_id][0]
                rating = listening[song_id][1]

            #check if plays is a digit
            if not plays.isdigit():
                plays = "0"

            #show the rating as stars
            if rating.isdigit() and int(rating) >= 1 and int(rating) <= 5:
                stars = "★" * int(rating) + "☆" * (5 - int(rating))
            else:
                stars = "Not rated"

            print(str(number).ljust(4) + title[:23].ljust(25) + artist[:15].ljust(17) + genre[:8].ljust(10) + plays.ljust(8) + stars)
            number += 1

        print("-" * WIDTH)
        print("Total songs:", len(songs))
