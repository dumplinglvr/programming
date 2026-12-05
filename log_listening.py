"""
MOODIFY -   Log Listening Activity

"""

import os

WIDTH = 80

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

# File locations
song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")

print("Listening file location:", listening_file)

def log_listening():
    
    print()
    print("=" * 15 + " ► LISTENING TRACKER ► " + "=" * 15)
    print()

    songs = []
    listening = []
    playlists = []
   
    # Read all songs
    try: 
        file = open(song_file, "r")

        for line in file:
            data = line.strip().split(",")
 
            if len(data) == 6 and data[0] != "Song ID":
                songs.append(data)
                         
        file.close()

    except FileNotFoundError:
        print("Song file not found!")
        return

    # Read all playlists
    try:
        file = open(playlist_file, "r")

        for line in file:
            data = line.strip().split(",")

            if len(data) == 3 and data[0] != "Playlist ID":
                playlists.append(data)

        file.close()

    except FileNotFoundError:
        print("Playlist file not found!")
        return

    # Read listening records
    try:
        file = open(listening_file, "r")

        for line in file:
            data = line.strip().split(",")

            if len(data) == 3 and data[0] != "Song ID":
                listening.append(data)

        file.close()

    except FileNotFoundError:
        print("Listening file not found!")
        return

        
    # Check whether songs are available
    if len(songs) == 0:
        print("No songs available!")
        return

    # Update another song
    while True:
        
        # Display available songs
        print("\nAvailable Songs:")
        
        for i in range(len(songs)):
             print("[" + str(i + 1) + "]", songs[i][1])

        # Ask user to select a song
        while True:
        
            choice = input("\nSelect a song: ").strip()

            if choice == "":
                print("Selection cannot be empty!")
                continue
            
            try:

                choice = int(choice)
                
                if choice < 1 or choice > len(songs):
                    print("Song not found!")
                else:
                    break

            except ValueError:
                print("Invalid selection! Please enter a whole number.")
            

        # Get selected song
        selected_song = songs[choice - 1]
        song_id = selected_song[0]

        # Find playlist name
        playlist_name = "Unknown Playlist"

        for playlist in playlists:

            if playlist[0] == selected_song[4]:
                playlist_name = playlist[1]
                break
    
        # Find the listening record using Song ID
        listening_record = None

        for record in listening:
            if record[0] == song_id:
                listening_record = record
                break

        # Create initial listening record if missing
        if listening_record == None:
            listening_record = [song_id, "0", "0"]
            listening.append(listening_record)
            
        # Check existing play count and rating
        try:
            current_plays = int(listening_record[1])
            current_rating = int(listening_record[2])

            if current_plays < 0 or current_rating < 0 or current_rating > 5:
                print("Invalid listening record!")
                return

        except ValueError:
            print("Invalid listening record!")
            return

        # Display current information
        print("\n♫ Now Updating")
        print("-" * WIDTH)
        print("Playlist:", playlist_name)
        print("Song:", selected_song[1])
        print("Current plays:", listening_record[1])
        print("Current rating:", listening_record[2], "/5")
        print("-" * WIDTH)

        # Update play count
        while True:
        
            additional_plays = input("\nAdditional plays: ").strip()

            if additional_plays == "":
                print("Number of plays cannot be empty!")
                continue

            try:
                additional_plays = int(additional_plays)
            
                if additional_plays <= 0:
                    print ("Please enter a valid number of plays.")
                else:
                    break
            
            except ValueError:
                print("Invalid number of plays! Please enter a whole number.")

        new_play_count = current_plays + additional_plays

        # Update rating
        while True:
        
            new_rating = input("Give your rating (1-5): ").strip()

            if new_rating == "":
                print("Rating cannot be empty!")
                continue

            try:
                new_rating = int(new_rating)
        
                if new_rating < 1 or new_rating > 5:
                    print("Rating must be between 1 and 5!")
                else:
                    break

            except ValueError:
                print("Invalid rating! Please enter a number between 1 and 5!")

        #Store previous rating
        old_rating = current_rating

        # Update listening information
        listening_record[1] = str(new_play_count)
        listening_record[2] = str(new_rating)

        # Save changes
        try:
            file = open(listening_file, "w")

            for record in listening:
                file.write(",".join(record) + "\n")

            file.close()

        except OSError:
            print("Unable to save listening records!")
            return

        # Display update message
        print("\n" + "-" * WIDTH)
        print("\n♫ LISTENING ACTIVITY UPDATED!")
        print("-" * WIDTH)

        print("Playlist:".ljust(20) + playlist_name)
        print("Song:".ljust(20) + selected_song[1])
        print("Total plays:".ljust(20) + str(new_play_count))
        print("Previous rating:".ljust(20) + str(old_rating) + "/5")
        print("New rating:".ljust(20) + str(new_rating) + "/5")
              
        print("-" * WIDTH)
        print("Your music journey has been updated!")

        # Ask whether to update anoter song
        while True:
        
            another = input("\nUpdate another song (Y/N): ").strip().upper()

            if another == "Y":
                break

            elif another == "N":
                print("\nReturning to Main Menu...")
                return

            else:
                print("Invalid choice! Please enter Y or N.")
            
    
