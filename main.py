
# ==================================
#       MOODIFY MUSIC MANAGER
#       READ SONG INFORMATION
# ==================================

def read_songs():

    # Open songs.txt
    with open("songs.txt", "r") as file:

        # Read each line
        for line in file:

            # Separate information using commas
            data = line.strip().split(",")

            # Store each piece of information
            song_id = data[0]
            title = data[1]
            artist = data[2]
            genre = data[3]
            playlist_id = data[4]

            # Display song information
            print("Song ID:", song_id)
            print("Song Title:", title)
            print("Artist:", artist)
            print("Genre:", genre)
            print("Playlist ID:", playlist_id)

            print("----------------------------")


# Run the function
read_songs()
