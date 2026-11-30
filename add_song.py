def add_song():

    print()
    print("========== ADD NEW SONG ==========")

    song_title = input("Enter song title: ")
    artist = input("Enter artist: ")
    genre = input("Enter genre: ")

    with open("songs.txt", "a") as file:
        file.write(song_title + "," + artist + "," + genre + "\n")

    print("Song added successfully!")
