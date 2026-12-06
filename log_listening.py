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

# Display overall music milestone
def show_milestone_card(total_plays):

    milestones = [
        (10, "First Listener"),
        (25, "Music Explorer"),
        (50, "Dedicated Listener"),
        (100, "Music Addict"),
        (500, "Music Legend")
    ]

    # Find current achievement
    current_achievement = "No Achievement Yet"
    current_target = 0

    for target, achievement in milestones:

        if total_plays >= target:
            current_achievement = achievement
            current_target = target
        
    # Find next milestone
    next_milestone = None

    for target, achievement in milestones:

        if total_plays < target:
            next_milestone = (target, achievement)
            break

    heading = "♫ MUSIC MILESTONE"

    information = [
        "Total Listening Plays  : " + str(total_plays),
        "Current Achievement    : " + current_achievement
    ]

    if next_milestone is None:

        information.extend([
            "Achievement            : Music Legend",
            "Status                 : All Unlocked!",
            "Progress               : 100%",
            "Progress Bar           : [" + "█" * 20 + "]"
        ])

    else:

        target, achievement = next_milestone

        percentage = int((total_plays / target) * 100)
        remaining = target - total_plays

        # Shorter progress bar
        bar_length = 20
        filled = int(bar_length * total_plays / target)

        progress_bar = "█" * filled + "░" * (bar_length - filled)

        information.extend([
            "Next Achievement       : " + achievement,
            "Target Plays           : " + str(target),
            "Progress               : " + str(percentage) + "%",
            "Progress Bar           : [" + progress_bar + "]",
            "Remaining Plays        : " + str(remaining)
        ])

    card_width = get_card_width(information, heading)

    print()
    print(("╔" + "═" * card_width + "╗").center(WIDTH))
    print(("║" + heading.center(card_width) + "║").center(WIDTH))
    print(("╠" + "═" * card_width + "╣").center(WIDTH))

    for text in information:
        card_line(text, card_width)

    print(("╚" + "═" * card_width + "╝").center(WIDTH))

# Achievement card
def show_achievement_card(achievement, target):
    
    heading = "🏆 ACHIEVEMENT UNLOCKED!"

    information = [
        "Achievement : " + achievement,
        "Total Plays : " + str(target),
        "Status      : Successfully Unlocked!"
    ]

    card_width = max(len(text) for text in information)

    print()
    print(heading.center(WIDTH))
    print(("╔" + "═" * card_width + "╗").center(WIDTH))

    for text in information:
        card_line(text, card_width)

    print(("╚" + "═" * card_width + "╝").center(WIDTH))
    
# Check newly unlocked music achievements
def check_achievement(old_total, new_total):

    milestones = [
        (10, "First Listener"),
        (25, "Music Explorer"),
        (50, "Dedicated Listener"),
        (100, "Music Addict"),
        (500, "Music Legend")
    ]

    for target, achievement in milestones:

        if old_total < target and new_total >= target:
            show_achievement_card(achievement, target)
           
            
def available_songs():
    
    print()
    print("=" * 49 + " ► LISTENING TRACKER ► " + "=" * 49)

    songs = []
    listening = []
    playlists = []
    original_lines = []
   
    # Read all songs
    try: 
        with open (song_file, "r", encoding="utf-8") as file:

            for line in file:
                data = line.strip().split(",")
 
                if len(data) == 6 and data[0] != "Song ID":
                    songs.append(data)

    except FileNotFoundError:
        print("\n✘ Song file not found!")
        return
    except OSError:
        print("\n✘ Unable to read song file!")
        return

    # Read all playlists
    try:
        with open (playlist_file, "r", encoding="utf-8") as file:

            for line in file:
                data = line.strip().split(",")

                if len(data) == 3 and data[0] != "Playlist ID":
                    playlists.append(data)

    except FileNotFoundError:
        print("\n✘ Playlist file not found!")
        return
    except OSError:
        print("\n✘ Unable to read playlist file!")
        return

    # Read listening records
    try:
        with open(listening_file, "r", encoding="utf-8") as file:

            for line in file:
                original_lines.append(line)

                data = line.strip().split(",")
                
                if (len(data) == 3 and data[0] != "Song ID"
                        and data[0] != "" and not data[0].startswith("#")):
                    listening.append(data)

    except FileNotFoundError:
        print("\n✘ Listening file not found!")
        print("Creating a new listening file...")

        try:
            with open (listening_file, "w", encoding="utf-8"):
                pass
            
            print("✓ New listening file created!")

        except OSError:
            print("\n✘ Unable to create listening file!")
            return

    except OSError:
        print("\n✘ Unable to read listening file!")
        return    
        
    # Check whether songs are available
    if len(songs) == 0:
        print("\n✘ No songs available!")
        return
    
    # Get all Song IDs from songs.txt
    available_song_ids = []

    for song in songs:
        available_song_ids.append(song[0])

    # Check listening records for duplicates and invalid values
    song_ids = []

    for record in listening:

        if record[0] in song_ids:
            print("\n✘ Duplicate listening record detected!")
            print("Song ID:", record[0])
            print("Please check your listening.txt file.")
            return

        song_ids.append(record[0])

        if record[0] not in available_song_ids:
            print("\n✘ Listening record contains an unknown Song ID!")
            print("Song ID:", record[0])
            return

        try:
            plays = int(record[1])
            rating = int(record[2])

            if plays < 0 or rating < 0 or rating > 5:
                print("\n✘ Invalid listening record!")
                print("Song ID:", record[0])
                print("Please check the play count and rating.")
                return

        except ValueError:
            print("\n✘ Invalid listening record!")
            print("Song ID:", record[0])
            print("Play count and rating must be whole numbers.")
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
        playlist_type = "Unknown"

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
        if listening_record is None:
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

        # Calculate total plays before updating
        total_plays_before = 0

        for record in listening:
            total_plays_before += int(record[1])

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

        # Calculate total plays after updating
        total_plays_after = 0

        for record in listening:
            total_plays_after += int(record[1])

        # Save changes
        temp_file = listening_file + ".tmp"
        
        try:
            updated_lines = []
            updated = False
            
            with open (temp_file, "w", encoding="utf-8") as file:

                for line in original_lines:

                    data = line.strip().split(",")

                    if (len(data) == 3 and data[0] == song_id
                        and data[0] != "Song ID"):

                        if not updated:
                            updated_line = ",".join(listening_record) + "\n"
                            file.write(updated_line)
                            updated_lines.append(updated_line)
                            updated = True

                        # Skip any additional duplicate records

                    else:
                        file.write(line)
                        updated_lines.append(line)

            os.replace(temp_file, listening_file)

            # Refresh original lines so later updates in this session
            original_lines = updated_lines
            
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

        # Check newly unlocked achievements
        check_achievement(total_plays_before, total_plays_after)

        # Ask whether to update anoter song
        while True:
        
            another = input("\nUpdate another song (Y/N): ").strip().upper()

            if another == "Y":
                break

            elif another == "N":
                print("\nReturning to Log Listening Menu...")
                return

            else:
                print("\n✘ Invalid choice! Please enter Y or N.")

# Calculate total listening plays and display milestone progress
def display_milestone_progress():

    total_plays = 0

    try:
        with open(listening_file, "r", encoding="utf-8") as file:

            for line in file:
                data = line.strip().split(",")

                # Ignore headings, comments and blank lines
                if (len(data) == 3 and data[0] != "Song ID"
                        and data[0] != "" and not data[0].startswith("#")):

                    try:
                        plays = int(data[1])

                        if plays < 0:
                            print("\n✘ Invalid play count in listening.txt!")
                            print("Song ID:", data[0])
                            return

                        total_plays += plays

                    except ValueError:
                        print("\n✘ Invalid play count in listening.txt!")
                        print("Song ID:", data[0])
                        return

    except FileNotFoundError:
        print("\n✘ Listening file not found!")
        return

    except OSError:
        print("\n✘ Unable to read listening file!")
        return

    show_milestone_card(total_plays)

    while True:
        choice = input("\nPress Enter to return to Log Listening Menu: ")

        if choice == "":
            print("\nReturning to Log Listening Menu...")
            break
        else:
            print("Invalid input. Please press Enter only.")

# Log Listening submenu
def log_listening():

    while True:
        
        print("┌─────────────────────────────────────┐".center(WIDTH))
        print("│            LOG LISTENING            │".center(WIDTH))
        print("├─────────────────────────────────────┤".center(WIDTH))
        print("│  [1] Available Songs                │".center(WIDTH))
        print("│  [2] Milestone Achievements         │".center(WIDTH))
        print("│  [3] Back to Main Menu              │".center(WIDTH))
        print("└─────────────────────────────────────┘".center(WIDTH))

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            available_songs()

        elif choice == "2":
            display_milestone_progress()

        elif choice == "3":
            print("\nReturning to Main Menu...")
            return
