"""
MOODIFY - Music Statistics & Summary Export
"""

import os

folder = os.path.dirname(os.path.abspath(__file__))
song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")
summary_file = os.path.join(folder, "summary.txt")


def ask_yes_no(prompt):
    # Keep asking until the user types Y or N. Returns True for Y
    answer = input(prompt).strip().upper()

    while answer not in ["Y", "N"]:
        print("✘ Please enter Y or N.")
        answer = input(prompt).strip().upper()

    return answer == "Y"


def load_data():
    """
    Read songs.txt, playlists.txt, and listening.txt safely.
    Returns (songs_list, playlists_dict, listening_dict)
    """
    songs = []
    playlists = {}   # {playlist_id: playlist_name}
    listening = {}   # {song_id: play_count (int)}

    if os.path.exists(playlist_file):
        with open(playlist_file, "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) >= 2 and data[0] != "Playlist ID":
                    playlists[data[0]] = data[1]

    if os.path.exists(song_file):
        with open(song_file, "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) >= 5 and data[0] != "Song ID":
                    songs.append(data)

    if os.path.exists(listening_file):
        with open(listening_file, "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) >= 2 and data[0] != "Song ID":
                    song_id = data[0]
                    plays = int(data[1]) if data[1].isdigit() else 0
                    listening[song_id] = plays

    return songs, playlists, listening


def build_summary_lines():
    """
    Compute statistics and return the formatted summary as a list of text lines.
    """
    songs, playlists, listening = load_data()

    total_songs = len(songs)

    # --- 1. Count songs per playlist ---
    # Initialize all existing playlists with 0 songs
    playlist_counts = {}
    for pid in playlists:
        playlist_counts[pid] = 0

    unassigned_count = 0

    for song in songs:
        pid = song[4]
        if pid == "None" or pid == "":
            unassigned_count += 1
        elif pid in playlist_counts:
            playlist_counts[pid] += 1
        else:
            # In case a song references a playlist ID not in playlists.txt
            playlists[pid] = "Unknown Playlist"
            playlist_counts[pid] = 1

    max_song_plays = 0
    most_played_songs = []
    genre_plays = {}

    for song in songs:
        song_id = song[0]
        title = song[1]
        artist = song[2]
        genre = song[3]

        plays = listening.get(song_id, 0)

        # Accumulate plays for this genre
        if genre in genre_plays:
            genre_plays[genre] += plays
        else:
            genre_plays[genre] = plays

        # Track highest played song(s)
        if plays > max_song_plays:
            max_song_plays = plays
            most_played_songs = [f"{title} ({song_id}) - {artist} [{plays} plays]"]
        elif plays == max_song_plays and plays > 0:
            most_played_songs.append(f"{title} ({song_id}) - {artist} [{plays} plays]")

    max_genre_plays = 0
    most_played_genres = []

    for genre, total_p in genre_plays.items():
        if total_p > max_genre_plays:
            max_genre_plays = total_p
            most_played_genres = [f"{genre} ({total_p} plays)"]
        elif total_p == max_genre_plays and total_p > 0:
            most_played_genres.append(f"{genre} ({total_p} plays)")

    lines = []
    lines.append("======== Music summary =======")
    lines.append(f"Total songs: {total_songs}")
    lines.append("")
    lines.append("Songs per playlist:")

    if len(playlist_counts) == 0 and unassigned_count == 0:
        lines.append("No playlists or songs found.")
    else:
        for pid, count in playlist_counts.items():
            pname = playlists[pid]
            lines.append(f"{pname} ({pid}): {count}")
        if unassigned_count > 0:
            lines.append(f"Unassigned (None): {unassigned_count}")

    lines.append("")

    if total_songs == 0 or max_song_plays == 0:
        lines.append("Most played song: None (0 plays yet)")
    else:
        lines.append("Most played song: " + ", ".join(most_played_songs))

    lines.append("")

    if total_songs == 0 or max_genre_plays == 0:
        lines.append("Most played genre: None (0 plays yet)")
    else:
        lines.append("Most played genre: " + ", ".join(most_played_genres))

    return lines


def export_summary(summary_lines=None):
    """
    Save the generated summary into summary.txt.
    Can be called directly from Main Menu or from generate_summary().
    """
    if summary_lines is None:
        summary_lines = build_summary_lines()

    try:
        with open(summary_file, "w") as file:
            for line in summary_lines:
                file.write(line + "\n")

        print()
        print("♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫")
        print("✔ Summary exported successfully to summary.txt!")
        print("Location:", summary_file)
        print("♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫")

    except OSError:
        print("\n✘ Error: Unable to save summary to summary.txt!")


def generate_summary():
    """
    Display music statistics on screen and offer to export to summary.txt.
    """
    print()
    print("=" * 22 + " ♫ MUSIC SUMMARY ♫ " + "=" * 22)

    summary_lines = build_summary_lines()

    print()
    for line in summary_lines:
        print(line)
    print("=" * 63)

    if ask_yes_no("\nExport this summary to summary.txt? (Y/N): "):
        export_summary(summary_lines)

    input("\nPress Enter to return to the Main Menu...")

if __name__ == "__main__":
    generate_summary()