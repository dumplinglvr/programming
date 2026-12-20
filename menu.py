"""
MOODIFY - Music Playlist Manager

"""

import os
from shared import read_lines

# Get folder location
folder = os.path.dirname(os.path.abspath(__file__))

song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")

# Read music data
def load_music_data():

    songs = []
    playlists = []
    listening_history = []

    # Read all files safely
    song_lines = read_lines(song_file, missing_ok=True)
    playlist_lines = read_lines(playlist_file, missing_ok=True)
    listening_lines = read_lines(listening_file, missing_ok=True)

    # Check for file-reading errors
    if song_lines is None or playlist_lines is None or listening_lines is None:
        return None

    # Read songs
    inside_comment = False

    for line in song_lines:

        line = line.strip()

        if '"""' in line:
            inside_comment = not inside_comment
            continue

        if inside_comment or line == "":
            continue

        record = line.split(",")

        if len(record) == 6 and record[0] != "Song ID":
            songs.append(record)

    # Read playlists
    inside_comment = False

    for line in playlist_lines:

        line = line.strip()

        if '"""' in line:
            inside_comment = not inside_comment
            continue

        if inside_comment or line == "":
            continue

        record = line.split(",")

        if len(record) == 3 and record[0] != "Playlist ID":
            playlists.append(record)

    # Read listening history
    inside_comment = False

    for line in listening_lines:

        line = line.strip()

        if '"""' in line:
            inside_comment = not inside_comment
            continue

        if inside_comment or line == "":
            continue

        record = line.split(",")

        if len(record) == 3 and record[0] != "Song ID":

            if record[1].isdigit():
                listening_history.append(record)

    return songs, playlists, listening_history

from add_song import add_song
from update_song import update_song
from display_playlist import display_playlist
from delete_song import delete_song
from log_listening import log_listening
from mood_recommendations import mood_recommendations
from generate_summary import generate_summary
from generate_summary import export_summary_menu
from music_battle import music_battle

# FIXED WIDTH
WIDTH = 120
INDENT = 5

# LINE
def show_line():
    print("_" * WIDTH)
# BOX
BOX = 35

def show_statistics():

    data = load_music_data()

    if data is None:
        return

    songs, playlists, listening_history = data

    total_songs = len(songs)
    total_playlists = len(playlists)
    total_plays = sum(int(record[1]) for record in listening_history)

    if total_plays >= 500:
        milestone = "Music Legend 👑"
    elif total_plays >= 100:
        milestone = "Certified Audiophile 🔥"
    elif total_plays >= 50:
        milestone = "Groove Explorer 🎶"
    elif total_plays >= 25:
        milestone = "Casual Listener 🎧"
    elif total_plays >= 10:
        milestone = "Music Newbie 🌱"
    else:
        milestone = "Unranked Beginner"

    print()
    print(" " * 2 + (f"♫ {total_songs} songs  ·  "
      f"{total_playlists} playlists  ·  "
      f"{total_plays} plays ♪").center(WIDTH))

    print(" " * 2 +(f"Current Milestone: {milestone}").center(WIDTH))
    
# MAIN MENU
def show_menu():

    print()
    print(" " * 2 + ("╔" + "═" * BOX + "╗").center(WIDTH))
    print(" " * 2 +("║" + "♫ MOODIFY ♪".center(BOX) + "║").center(WIDTH))
    print(" " * 2 +("║" + "YOUR MOOD · YOUR MUSIC".center(BOX) + "║").center(WIDTH))
    print(" " * 2 +("╚" + "═" * BOX + "╝").center(WIDTH))

    # Display music statistics
    show_statistics()
    show_line()

    print()
    print("  MAIN MENU".center(WIDTH))
    print()

    print(" " * INDENT + ("[1] ♫ Add New Song".ljust(30)).center(WIDTH - 7))
    print(" " * INDENT + ("[2] ✎ Update Song".ljust(30)).center(WIDTH - 7))
    print(" " * INDENT + ("[3] ✖ Delete Song".ljust(30)).center(WIDTH - 7))
    print(" " * INDENT + ("[4] ► Log Listening Activity".ljust(30)).center(WIDTH - 7))
    print(" " * INDENT + ("[5] ≡ Display Playlist".ljust(30)).center(WIDTH - 7))
    print(" " * INDENT + ("[6] ▣ Listening Summary".ljust(30)).center(WIDTH - 7))
    print(" " * INDENT + ("[7] ⇩ Export Summary".ljust(30)).center(WIDTH - 7))
    
    show_line()
    print()
    print("    SPECIAL FEATURES".center(WIDTH))
    print()

    print(" " * INDENT + ("[8] ☺ Mood Recommendations".ljust(30)).center(WIDTH - 7))
    print(" " * INDENT + ("[9] ⚑ Music Battle".ljust(30)).center(WIDTH - 7))
    
    show_line()
    print()
    print(" " * INDENT + ("[10] ✕ Exit".ljust(30)).center(WIDTH - 7))
    print()
        
# MAIN PROGRAM
def main():
    
    while True:

        show_menu()

        choice = input("Enter your choice: ")
        choice = choice.upper()

        match choice:

            case "1":
                add_song()

            case "2":
                update_song()

            case "3":
                delete_song()

            case "4":
                 log_listening()

            case "5":
                display_playlist()

            case "6":
                generate_summary()

            case "7":
                export_summary_menu()

            case "8":
                mood_recommendations()

            case "9":
                music_battle()

            case "10" :
                print("\nThank you for using Moodify!")
                break

            case _:
                print("\nInvalid choice. Please try again")

#START THE PROGRAM
if __name__ == "__main__":
    main()

            
    
