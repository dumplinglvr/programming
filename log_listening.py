"""
MOODIFY -   Log Listening Activity

"""

import os
import textwrap

WIDTH = 120

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

# File locations
song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")

print("Listening file location:", listening_file)

def card_line(text, card_width):
    lines = textwrap.wrap(text, card_width)

    for line in lines:
        print(("║" + line.ljust(card_width) + "║").center(WIDTH))

def get_card_width(information, heading):
    longest = max(len(text) for text in information)
    return min(max(30, longest, len(heading)), WIDTH - 4)

# Display current listening information
def show_updating_card(song_id, song_title, artist, genre,
                       playlist_name, playlist_type, song_mood,
                       play_count, rating):

    heading = "♫ NOW UPDATING"
    
    information = [
        "Song ID        : " + song_id,
        "Title          : " + song_title,
        "Artist         : " + artist,
        "Genre          : " + genre,
        "Playlist       : " + playlist_name,
        "Playlist Type  : " + playlist_type,
        "Song Mood      : " + song_mood,
        "Current Plays  : " + str(play_count),
        "Current Rating : " + str(rating) + "/5"
    ]

    card_width = get_card_width(information, heading)

    print()
    print(("╔" + "═" * card_width + "╗").center(WIDTH))
    print(("║" + "♫ NOW UPDATING".center(card_width) + "║").center(WIDTH))
    print(("╠" + "═" * card_width + "╣").center(WIDTH))

    for text in information[:6]:
        card_line(text, card_width)
        
    print(("╠" + "═" * card_width + "╣").center(WIDTH))

    
    for text in information[6:]:
        card_line(text, card_width)

    print(("╚" + "═" * card_width + "╝").center(WIDTH))

# Display updated listening information
def show_updated_card(song_id, song_title, artist, genre,
                       playlist_name, playlist_type, song_mood,
                       play_count, old_rating, rating):

    heading = "♫ LISTENING ACTIVITY UPDATED!"
    
    information = [
        "Song ID        : " + song_id,
        "Title          : " + song_title,
        "Artist         : " + artist,
        "Genre          : " + genre,
        "Playlist       : " + playlist_name,
        "Playlist Type  : " + playlist_type,
        "Song Mood      : " + song_mood,
        "Total Plays    : " + str(play_count),
        "Previous Rating: " + str(old_rating) + "/5",
        "New Rating     : " + str(rating) + "/5"
    ]

    card_width = get_card_width(information, heading)

    print()
    print(("╔" + "═" * card_width + "╗").center(WIDTH))
    print(("║" + "♫ UPDATE SUMMARY".center(card_width) + "║").center(WIDTH))
    print(("╠" + "═" * card_width + "╣").center(WIDTH))

    for text in information[:6]:
        card_line(text, card_width)
        
    print(("╠" + "═" * card_width + "╣").center(WIDTH))

    
    for text in information[6:]:
        card_line(text, card_width)

    print(("╚" + "═" * card_width + "╝").center(WIDTH))
    
def log_listening():
    
    print()
    print("=" * 49 + " ► LISTENING TRACKER ► " + "=" * 49)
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
        print("\n✘ Song file not found!")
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
        print("\n✘ Playlist file not found!")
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
        print("\n✘ Listening file not found!")
        return

        
    # Check whether songs are available
    if len(songs) == 0:
        print("\n✘ No songs available!")
        return

    # Update another song
    while True:
        
        # Display available songs
        print()
        box_width = 35

        print(("┌" + "─" * box_width + "┐").center(WIDTH))
        print(("│" + "Available Songs".center(box_width) + "│").center(WIDTH))
        print(("├" + "─" * box_width + "┤").center(WIDTH))

        for i in range(len(songs)):
            song_name = "[" + str(i + 1) + "] " + songs[i][1]

            song_lines = textwrap.wrap(song_name, box_width)

            for line in song_lines:
                row = "│" + line.ljust(box_width) + "│"
                print(row.center(WIDTH))

        print(("└" + "─" * box_width + "┘").center(WIDTH))
    
        # Ask user to select a song
        while True:
        
            choice = input("\nSelect a song: ").strip()

            if choice == "":
                print("\n✘ Selection cannot be empty!")
                continue
            
            try:

                choice = int(choice)
                
                if choice < 1 or choice > len(songs):
                    print("\n✘ Song not found!")
                else:
                    break

            except ValueError:
                print("\n✘ Invalid selection! Please enter a whole number.")
            

        # Get selected song
        selected_song = songs[choice - 1]
        song_id = selected_song[0]

        # Find playlist name
        playlist_name = "Unknown Playlist"
        playlist_type = "Unkown"

        for playlist in playlists:

            if playlist[0] == selected_song[4]:
                playlist_name = playlist[1]
                playlist_type = playlist[2]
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
                print("\n✘ Invalid listening record!")
                return

        except ValueError:
            print("\n✘ Invalid listening record!")
            return

        # Display current information
        show_updating_card(
            song_id,
            selected_song[1],
            selected_song[2],
            selected_song[3],
            playlist_name,
            playlist_type,
            selected_song[5],
            current_plays,
            current_rating
        )
    
        # Update play count
        while True:
        
            additional_plays = input("\nAdditional plays: ").strip()

            if additional_plays == "":
                print("\n✘ Number of plays cannot be empty!")
                continue

            try:
                additional_plays = int(additional_plays)
            
                if additional_plays <= 0:
                    print ("\n✘ Please enter a valid number of plays.")
                else:
                    break
            
            except ValueError:
                print("\n✘ Invalid number of plays! Please enter a whole number.")

        new_play_count = current_plays + additional_plays

        # Update rating
        while True:
        
            new_rating = input("Give your rating (1-5): ").strip()

            if new_rating == "":
                print("\n✘ Rating cannot be empty!")
                continue

            try:
                new_rating = int(new_rating)
        
                if new_rating < 1 or new_rating > 5:
                    print("\n✘ Rating must be between 1 and 5!")
                else:
                    break

            except ValueError:
                print("\n✘ Invalid rating! Please enter a number between 1 and 5!")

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
            print("\n✘ Unable to save listening records!")
            return

        # Display updated information
        show_updated_card(
            song_id,
            selected_song[1],
            selected_song[2],
            selected_song[3],
            playlist_name,
            playlist_type,
            selected_song[5],
            new_play_count,
            old_rating,
            new_rating
        )

        print("\n✓ Your music journey has been updated!")

        # Ask whether to update anoter song
        while True:
        
            another = input("\nUpdate another song (Y/N): ").strip().upper()

            if another == "Y":
                break

            elif another == "N":
                print("\nReturning to Main Menu...")
                return

            else:
                print("\n✘ Invalid choice! Please enter Y or N.")
            
    
