"""
MOODIFY - Display Playlist

"""
import os
import textwrap

# get folder location
folder = os.path.dirname(os.path.abspath(__file__))

# file locations
song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")

WIDTH = 120

# read all playlists from playlists.txt
def load_playlists():

    playlists = []

    if os.path.exists(playlist_file):

        with open(playlist_file, "r") as file:

            for line in file:
                data = line.strip().split(",")

                # skip blank or incomplete lines
                if len(data) == 3 and data[0] != "Playlist ID":
                    playlists.append(data)

    return playlists


# read listening records 
def load_listening():

    listening = {}

    if os.path.exists(listening_file):

        with open(listening_file, "r") as file:

            for line in file:
                data = line.strip().split(",")

                if len(data) == 3 and data[0] != "Song ID":
                    listening[data[0]] = [data[1], data[2]]

    return listening


# read the songs that belong to one playlist
def load_playlist_songs(playlist_id):

    songs = []

    if os.path.exists(song_file):

        with open(song_file, "r") as file:

            for line in file:
                data = line.strip().split(",")

                if len(data) == 6 and data[0] != "Song ID" and data[4] == playlist_id:
                    songs.append(data)

    return songs

# used to sort songs by title 
def get_title(song):
    return song[1].lower()

# show the playlists in a box
def show_playlist_menu(playlists):

    heading = "Choose a playlist"

    options = []
    number = 1

    for playlist in playlists:
        options.append("[" + str(number) + "] " + playlist[1] + " (" + playlist[2] + ")")
        number += 1

    # box is as wide as the longest text
    longest = len(heading)

    for option in options:
        if len(option) > longest:
            longest = len(option)

    box_width = longest + 6

    print()
    print(("┌" + "─" * box_width + "┐").center(WIDTH))
    print(("│" + heading.center(box_width) + "│").center(WIDTH))
    print(("├" + "─" * box_width + "┤").center(WIDTH))

    for option in options:
        print(("│  " + option.ljust(box_width - 2) + "│").center(WIDTH))

    print(("└" + "─" * box_width + "┘").center(WIDTH))


# ask the user to pick a playlist
def choose_playlist(playlists):

    show_playlist_menu(playlists)

    choice = input("\nEnter playlist number (or press Enter to go back): ").strip()

    while choice != "" and (not choice.isdigit()
                            or int(choice) < 1
                            or int(choice) > len(playlists)):

        print("\n✘ Invalid choice! Please select 1-" + str(len(playlists)) + " or press Enter.")
        choice = input("\nEnter playlist number (or press Enter to go back): ").strip()

    # if empty, go back
    if choice == "":
        return None

    return playlists[int(choice) - 1]

# ask use how they want to sort the songs by in the playlist
def choose_sort():

    heading = "Choose how to sort your songs"

    options = [
        "[1] Alphabetical (A to Z)",
        "[2] Plays (high to low)",
        "[3] Rating (high to low)"
    ]

    longest = len(heading)

    for option in options:
        if len(option) > longest:
            longest = len(option)

    box_width = longest + 6

    print()
    print(("┌" + "─" * box_width + "┐").center(WIDTH))
    print(("│" + heading.center(box_width) + "│").center(WIDTH))
    print(("├" + "─" * box_width + "┤").center(WIDTH))

    for option in options:
         print(("│  " + option.ljust(box_width - 2) + "│").center(WIDTH))

    print(("└" + "─" * box_width + "┘").center(WIDTH))

    choice = input("\nEnter sorting option (1-3): ").strip()

    while choice not in ["1", "2", "3"]:
        print("\n✘ Invalid choice! Please enter 1, 2 or 3")
        choice = input("\nEnter sorting option (1-3): ").strip()

    return choice

def get_line(lines, i):

    if i < len(lines):
        return lines[i]

    return ""


def show_playlist_songs(playlist, songs, listening, sort_choice):

    playlist_name = playlist[1]
    playlist_type = playlist[2]

    # sort songs based on user choice
    if sort_choice == "1":
        songs.sort(key=get_title)         #alphebatically

    else:
        if sort_choice == "2":            # plays or rating
            sort_index = 0

        else:
            sort_index = 1

        for i in range(len(songs)):

            for j in range(i + 1, len(songs)):
                value1 = "0"
                value2 = "0"

                if songs[i][0] in listening:
                    value1 = listening[songs[i][0]][sort_index]

                if songs[j][0] in listening:
                    value2 = listening[songs[j][0]][sort_index]

                if not value1.isdigit():
                    value1 = "0"

                if not value2.isdigit():
                    value2 = "0"

                if int(value1) < int(value2):
                    temp = songs[i]
                    songs[i] = songs[j]
                    songs[j] = temp

    number_width = 4
    plays_width = 8
    rating_width = 12

    remaining_width = WIDTH - (number_width + plays_width + rating_width)

    title_width = int(remaining_width * 0.30)
    artist_width = int(remaining_width * 0.20)
    genre_width = int(remaining_width * 0.12)
    playlist_width = int(remaining_width * 0.23)

    type_width = remaining_width - (
        title_width + artist_width + genre_width + playlist_width
    )

    # display playlists
    print()
    if sort_choice == "1":
        sort_name = "Alphabetical (A-Z)"

    elif sort_choice == "2":
        sort_name = "Most Plays"

    else:
        sort_name = "Highest Rating"

    print(("Playlist Songs - " + playlist_name + " (" + sort_name + ")").center(WIDTH))

    print("-" * WIDTH)

    print(
        "#".ljust(number_width) +
        "Title".ljust(title_width) +
        "Artist".ljust(artist_width) +
        "Genre".ljust(genre_width) +
        "Playlist".ljust(playlist_width) +
        "Type".ljust(type_width) +
        "Plays".ljust(plays_width) +
        "Rating".ljust(rating_width)
    )

    print("-" * WIDTH)

    # one row for every song
    number = 1

    for song in songs:
        song_id = song[0]

        plays = "0"
        rating = "0"

        # get plays and rating
        if song_id in listening:
            plays = listening[song_id][0]
            rating = listening[song_id][1]

        # check if plays is a digit
        if not plays.isdigit():
            plays = "0"

        # show the rating as stars
        if rating.isdigit() and int(rating) >= 1 and int(rating) <= 5:
            stars = "★" * int(rating) + "☆" * (5 - int(rating))
        else:
            stars = "Not rated"

        # wrap long text onto extra lines
        title_lines = textwrap.wrap(song[1], title_width - 1) or [""]
        artist_lines = textwrap.wrap(song[2], artist_width - 1) or [""]
        genre_lines = textwrap.wrap(song[3], genre_width - 1) or [""]
        playlist_lines = textwrap.wrap(playlist_name, playlist_width - 1) or [""]
        type_lines = textwrap.wrap(playlist_type, type_width - 1) or [""]

        # tallest column decides how many lines it needs 
        max_lines = max(len(title_lines), len(artist_lines), len(genre_lines), len(playlist_lines), len(type_lines))

        for i in range(max_lines):

            # number, plays and rating only show on the first line
            if i == 0:
                number_text = str(number)
                plays_text = plays
                rating_text = stars
            else:
                number_text = ""
                plays_text = ""
                rating_text = ""

            print(
                number_text.ljust(number_width) +
                get_line(title_lines, i).ljust(title_width) +
                get_line(artist_lines, i).ljust(artist_width) +
                get_line(genre_lines, i).ljust(genre_width) +
                get_line(playlist_lines, i).ljust(playlist_width) +
                get_line(type_lines, i).ljust(type_width) +
                plays_text.ljust(plays_width) +
                rating_text.ljust(rating_width)
            )

        number += 1

    print("-" * WIDTH)
    print("Total songs:", len(songs))

def display_playlist():

    print()
    print("=" * 49 + " ≡ DISPLAY PLAYLIST ≡ " + "=" * 49)

    playlists = load_playlists()

    # check if there are any playlists
    if len(playlists) == 0:
        print("\n✘ No playlists found. Add a song and create a playlist first!")
        input("\nPress Enter to return to the Main Menu...")
        return

    # keep going until the user presses enter to go back
    while True:

        # STEP 1: choose a playlist
        playlist = choose_playlist(playlists)

        if playlist is None:
            print("\nReturning to Main Menu...")
            return

        # STEP 2: show its songs
        songs = load_playlist_songs(playlist[0])

        if len(songs) == 0:
            print("\n✘ No songs found in", playlist[1] + "!")
            continue

        listening = load_listening()

        # STEP 3: choose how to sort the songs
        sort_choice = choose_sort()

        # STEP 4: display songs
        show_playlist_songs(playlist, songs, listening, sort_choice)