"""
MOODIFY - Music Statistics & Summary Export
"""

import os
import textwrap

WIDTH = 120

# Get folder location (matches group architecture)
folder = os.path.dirname(os.path.abspath(__file__))

# File locations
song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")
summary_file = os.path.join(folder, "summary.txt")

def format_label(label, value):
    return label.ljust(22) + ": " + value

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
        with open(playlist_file, "r", encoding="utf-8") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) >= 2 and data[0] != "Playlist ID":
                    playlists[data[0]] = data[1]

    if os.path.exists(song_file):
        with open(song_file, "r", encoding="utf-8") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) >= 5 and data[0] != "Song ID":
                    songs.append(data)

    if os.path.exists(listening_file):
        with open(listening_file, "r", encoding="utf-8") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) >= 2 and data[0] != "Song ID":
                    song_id = data[0]
                    plays = int(data[1]) if data[1].isdigit() else 0
                    listening[song_id] = plays

    return songs, playlists, listening


def get_mood_vibe(mood):
    """
    Return a fun listener personality quote based on the top mood.
    """
    vibes = {
        "Happy": "Sunshine & Good Vibes Only 🌞",
        "Sad": "Certified Late-Night Overthinker 🌙",
        "Relaxed": "Zen Master of Chill Beats 🍃",
        "Energetic": "Non-Stop Hype Machine 🔥",
        "Focused": "Deep Work & Study Mode 📚",
        "Heartbroken": "Main Character in a Rainy Movie 💔",
        "Anxious": "Seeking Comfort Through Melody 🎧",
        "Sleepy": "Dreamland Soundtrack Curator 😴",
        "Stressed": "Music Therapy Survivor 💆",
        "Bored": "Always Hunting for Fresh Beats 🔍",
        "Motivated": "Unstoppable Hustle Energy 💪",
        "Excited": "Living Life at Full Volume 🤩"
    }
    return vibes.get(mood, "Eclectic Music Explorer 🎵")


def get_achievement_rank(total_plays):

    milestones = [
        (10, "Music Newbie 🌱"),
        (25, "Casual Listener 🎧"),
        (50, "Groove Explorer 🎶"),
        (100, "Certified Audiophile 🔥"),
        (500, "Music Legend 👑")
    ]

    current_achievement = "Unranked Beginner"
    next_achievement = None
    target_plays = 0

    # Find current and next achievement
    for target, achievement in milestones:

        if total_plays >= target:
            current_achievement = achievement

        else:
            next_achievement = achievement
            target_plays = target
            break

    # Display achievement information
    if next_achievement is None:
        return [
            format_label("Achievement Rank", current_achievement),
            format_label("Next Achievement", "All Unlocked!"),
            format_label("Target Plays", "500 (Maximum Rank)")
        ]

    return [
        format_label("Achievement Rank", current_achievement),
        format_label("Next Achievement", next_achievement),
        format_label("Target Plays", str(target_plays))
    ]

def compute_summary_sections():
    """
    Compute statistics and return grouped sections for box display & file export.
    """
    songs, playlists, listening = load_data()
    total_songs = len(songs)

    # --- 1. Count songs per playlist ---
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
            playlists[pid] = "Unknown Playlist"
            playlist_counts[pid] = 1

    # --- 2. Accumulate plays for songs, genres, and moods ---
    total_plays = 0
    max_song_plays = 0
    most_played_songs = []
    genre_plays = {}
    mood_plays = {}

    for song in songs:
        song_id = song[0]
        title = song[1]
        artist = song[2]
        genre = song[3]
        mood = song[5] if len(song) >= 6 else "Unknown"

        plays = listening.get(song_id, 0)
        total_plays += plays

        genre_plays[genre] = genre_plays.get(genre, 0) + plays
        mood_plays[mood] = mood_plays.get(mood, 0) + plays

        if plays > max_song_plays:
            max_song_plays = plays
            most_played_songs = [f"{title} ({song_id}) - {artist} [{plays} plays]"]
        elif plays == max_song_plays and plays > 0:
            most_played_songs.append(f"{title} ({song_id}) - {artist} [{plays} plays]")

    # --- 3. Find genre(s) with the most plays ---
    max_genre_plays = 0
    most_played_genres = []

    for genre, total_p in genre_plays.items():
        if total_p > max_genre_plays:
            max_genre_plays = total_p
            most_played_genres = [f"{genre} ({total_p} plays)"]
        elif total_p == max_genre_plays and total_p > 0:
            most_played_genres.append(f"{genre} ({total_p} plays)")

    # --- 4. Find mood(s) with the most plays ---
    max_mood_plays = 0
    top_moods = []

    for mood, total_m in mood_plays.items():
        if total_m > max_mood_plays:
            max_mood_plays = total_m
            top_moods = [mood]
        elif total_m == max_mood_plays and total_m > 0:
            top_moods.append(mood)

    # --- Section 1: Overview & Songs per playlist ---
    sec_overview = [
        f"Total songs        : {total_songs}",
        f"Total plays        : {total_plays}",
        "",
        "Songs per playlist :"
    ]

    if len(playlist_counts) == 0 and unassigned_count == 0:
        sec_overview.append("  - No playlists or songs found.")
    else:
        for pid, count in playlist_counts.items():
            pname = playlists[pid]
            sec_overview.append(f"  - {pname} ({pid}): {count}")
        if unassigned_count > 0:
            sec_overview.append(f"  - Unassigned (None): {unassigned_count}")

    # --- Section 2: Most played song & genre ---
    sec_highlights = []
    if total_songs == 0 or max_song_plays == 0:
        sec_highlights.append("Most played song   : None (0 plays yet)")
    else:
        sec_highlights.append("Most played song   : " + ", ".join(most_played_songs))

    if total_songs == 0 or max_genre_plays == 0:
        sec_highlights.append("Most played genre  : None (0 plays yet)")
    else:
        sec_highlights.append("Most played genre  : " + ", ".join(most_played_genres))

    # --- Section 3: Mood & Listener Profile ---
    sec_profile = []

    if total_songs == 0 or max_mood_plays == 0:
        sec_profile.append(format_label("Most listened mood", "None (0 plays yet)"))
        sec_profile.append(format_label("Listener Vibe", "Waiting for your first play 🎵"))

    else:
        mood_labels = [f"{m} ({max_mood_plays} plays)" for m in top_moods]

        sec_profile.append(format_label("Most listened mood", ", ".join(mood_labels)))

        if len(top_moods) == 1:
            sec_profile.append(format_label("Listener Vibe", get_mood_vibe(top_moods[0])))
        else:
            sec_profile.append(format_label("Listener Vibe", "Multi-Mood Shapeshifter 🎭"))

    sec_profile.extend(get_achievement_rank(total_plays))

    return [sec_overview, sec_highlights, sec_profile]

def box_line(text, box_width):
    """
    Print a single centered box row with left/right padding matching Pic 2 style.
    """
    inner_width = box_width - 4
    if text == "":
        print(("│" + " " * box_width + "│").center(WIDTH))
        return

    wrapped = textwrap.wrap(text, inner_width)
    for line in wrapped:
        print(("│  " + line.ljust(inner_width) + "  │").center(WIDTH))


def show_summary_box(sections):
    """
    Display the summary inside a centered single-line box matching teammate's Pic 2 UI.
    """
    heading = "MUSIC SUMMARY"
    box_width = 72

    print()
    print(("┌" + "─" * box_width + "┐").center(WIDTH))
    print(("│" + " " * box_width + "│").center(WIDTH))
    print(("│" + heading.center(box_width) + "│").center(WIDTH))
    print(("│" + " " * box_width + "│").center(WIDTH))
    print(("├" + "─" * box_width + "┤").center(WIDTH))
    print(("│" + " " * box_width + "│").center(WIDTH))

    for i in range(len(sections)):
        for line in sections[i]:
            box_line(line, box_width)
        print(("│" + " " * box_width + "│").center(WIDTH))
        if i < len(sections) - 1:
            print(("├" + "─" * box_width + "┤").center(WIDTH))
            print(("│" + " " * box_width + "│").center(WIDTH))

    print(("└" + "─" * box_width + "┘").center(WIDTH))


def export_summary(sections=None):
    """
    Save the generated summary into summary.txt.
    Can be called directly from Main Menu or from generate_summary().
    """
    if sections is None:
        sections = compute_summary_sections()

    try:
        with open(summary_file, "w", encoding="utf-8") as file:
            file.write("======== Music summary =======\n")
            for i in range(len(sections)):
                for line in sections[i]:
                    file.write(line + "\n")
                if i < len(sections) - 1:
                    file.write("-" * 40 + "\n")

        print("\n✔ Summary exported successfully to summary.txt!")

    except OSError:
        print("\n✘ Error: Unable to save summary to summary.txt!")


def generate_summary():
    """
    Display music statistics in a centered box and offer to export to summary.txt.
    """
    sections = compute_summary_sections()
    show_summary_box(sections)

    print()
    if ask_yes_no("Export this summary to summary.txt? (Y/N): "):
        export_summary(sections)

    input("\nPress Enter to return to the Main Menu...")


# Standalone test
if __name__ == "__main__":
    generate_summary()