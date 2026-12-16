"""
MOODIFY - Music Statistics & Summary Export
"""

import os

WIDTH = 120         # screen width 
BOX_WIDTH = 72      # width inside the box
BAR_LENGTH = 20     # length of the progress bar

# Get folder location (matches group architecture)
folder = os.path.dirname(os.path.abspath(__file__))

# File locations
song_file = os.path.join(folder, "songs.txt")
playlist_file = os.path.join(folder, "playlists.txt")
listening_file = os.path.join(folder, "listening.txt")
summary_file = os.path.join(folder, "summary.txt")
battle_score_file = os.path.join(folder, "battle_scores.txt")


def format_label(label, value):
    return label.ljust(18) + ": " + value


def make_bar(value, total, length):
    """Return a bar like ████░░░░ showing value out of total."""
    filled = value * length // total if total > 0 else 0
    filled = min(filled, length)
    return "█" * filled + "░" * (length - filled)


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
        "Happy": "Sunshine & Good Vibes Only",
        "Sad": "Certified Late-Night Overthinker",
        "Relaxed": "Zen Master of Chill Beats",
        "Energetic": "Non-Stop Hype Machine",
        "Focused": "Deep Work & Study Mode",
        "Heartbroken": "Main Character in a Rainy Movie",
        "Anxious": "Seeking Comfort Through Melody",
        "Sleepy": "Dreamland Soundtrack Curator",
        "Stressed": "Music Therapy Survivor",
        "Bored": "Always Hunting for Fresh Beats",
        "Motivated": "Unstoppable Hustle Energy",
        "Excited": "Living Life at Full Volume"
    }
    return vibes.get(mood, "Eclectic Music Explorer")


def get_achievement_rank(total_plays):
    """
    Return the rank lines: Achievement Rank, Next Achievement,
    Target Plays and a progress bar toward the target.
    """
    milestones = [
        (10, "Music Newbie"),
        (25, "Casual Listener"),
        (50, "Groove Explorer"),
        (100, "Certified Audiophile"),
        (500, "Music Legend")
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

    # All ranks unlocked
    if next_achievement is None:
        return [
            format_label("Achievement Rank", current_achievement),
            format_label("Next Achievement", "All Unlocked!"),
            format_label("Target Plays", "500 plays (Maximum Rank)"),
            format_label(
                "Progress Bar",
                "[" + "█" * BAR_LENGTH + "]  " + str(total_plays) + " plays  (MAX)"
            )
        ]

    bar = make_bar(total_plays, target_plays, BAR_LENGTH)
    percent = total_plays * 100 // target_plays

    return [
        format_label("Achievement Rank", current_achievement),
        format_label("Next Achievement", next_achievement),
        format_label("Target Plays", str(target_plays) + " plays"),
        format_label(
            "Progress Bar",
            f"[{bar}]  {total_plays}/{target_plays}  ({percent}%)"
        )
    ]

def load_battle_scores():

    scores = {}

    if os.path.exists(battle_score_file):
        with open (battle_score_file, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) >= 2 and data[1].isdigit():
                    scores[data[0]] = int(data[1])

    return scores
            

def compute_summary_sections():
    """
    Compute statistics and return grouped sections for box display & file export.
    """
    songs, playlists, listening = load_data()
    battle_scores = load_battle_scores()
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
            most_played_genres = [f"{genre} [{total_p} plays]"]
        elif total_p == max_genre_plays and total_p > 0:
            most_played_genres.append(f"{genre} [{total_p} plays]")

    # --- 4. Find mood(s) with the most plays ---
    max_mood_plays = 0
    top_moods = []

    for mood, total_m in mood_plays.items():
        if total_m > max_mood_plays:
            max_mood_plays = total_m
            top_moods = [mood]
        elif total_m == max_mood_plays and total_m > 0:
            top_moods.append(mood)

    # --- Section 1: Totals & Songs per playlist ---
    sec_overview = [
        f"♫ Total Songs : {total_songs}        ▶ Total Plays : {total_plays}",
        "",
        "Songs per playlist :"
    ]

    if len(playlist_counts) == 0 and unassigned_count == 0:
        sec_overview.append("  ● No playlists or songs found.")
    else:
        for pid, count in playlist_counts.items():
            sec_overview.append(f"  ● {playlists[pid]} ({pid}): {count}")
        if unassigned_count > 0:
            sec_overview.append(f"  ● Unassigned (None): {unassigned_count}")

    # --- Section 2: Top song, genre & mood ---
    sec_highlights = []

    if total_songs == 0 or max_song_plays == 0:
        sec_highlights.append("Top Song  : None (0 plays yet)")
    else:
        sec_highlights.append("Top Song  : " + ", ".join(most_played_songs))

    if total_songs == 0 or max_genre_plays == 0:
        sec_highlights.append("Top Genre : None (0 plays yet)")
    else:
        sec_highlights.append("Top Genre : " + ", ".join(most_played_genres))

    if total_songs == 0 or max_mood_plays == 0:
        sec_highlights.append("Top Mood  : None (0 plays yet)")
    else:
        mood_labels = [f"{m} [{max_mood_plays} plays]" for m in top_moods]
        sec_highlights.append("Top Mood  : " + ", ".join(mood_labels))

    # --- Section 3: Listener profile & achievement ---
    sec_profile = []

    if total_songs == 0 or max_mood_plays == 0:
        sec_profile.append(format_label("Listener Vibe", "Waiting for your first play"))
    elif len(top_moods) == 1:
        sec_profile.append(format_label("Listener Vibe", get_mood_vibe(top_moods[0])))
    else:
        sec_profile.append(format_label("Listener Vibe", "Multi-Mood Shapeshifter"))

    sec_profile.extend(get_achievement_rank(total_plays))

    # --- Section 4: Music battle statistics ---
    sec_battle = []
    
    total_battle_points = 0
    songs_with_points = 0
    battle_ranking = []
    
    for song in songs:
        song_id = song[0]
        points = battle_scores.get(song_id, 0)
        total_battle_points += points
    
        if points > 0:
            songs_with_points += 1
            battle_ranking.append([points, song[1], song[2]])
    
    battle_ranking.sort(reverse=True)
    
    sec_battle.append("Total Battle Points  : " + str(total_battle_points))
    sec_battle.append("Songs with Points    : " + str(songs_with_points))
    
    if len(battle_ranking) == 0:
        sec_battle.append("Top Battle Song     : None (No battles yet)")
    
    else:
        sec_battle.append(
                "Top Battle Song      : " + battle_ranking[0][1] + " - " + battle_ranking[0][2] + " (" + str(battle_ranking[0][0]) + " pts)"
            )
    
        sec_battle.append("")
        sec_battle.append("Top 5 Battle Songs :")
    
        for i in range(min(5, len(battle_ranking))):
            sec_battle.append(
                "  #" + str(i + 1) + " " + battle_ranking[i][1] + " - " + battle_ranking[i][2] + " (" + str(battle_ranking[i][0]) + " pts)"
            )

    return [sec_overview, sec_highlights, sec_profile, sec_battle]


def box_row(text):
    """Return one row of the box. Very long text is split into extra rows."""
    inner = BOX_WIDTH - 4
    rows = []

    while len(text) > inner:
        cut = text.rfind(" ", 6, inner)     # split at a space
        if cut == -1:
            cut = inner
        rows.append("║  " + text[:cut].ljust(inner) + "  ║")
        text = "    " + text[cut:].strip()    # indent the rest

    rows.append("║  " + text.ljust(inner) + "  ║")
    return rows


def build_box(sections):
    """Build the whole summary box as a list of text lines."""
    inner = BOX_WIDTH - 4
    blank = "║" + " " * BOX_WIDTH + "║"
    divider = "╠" + "═" * BOX_WIDTH + "╣"
    heading = "♪ ♫  MUSIC SUMMARY  ♫ ♪"

    box = ["╔" + "═" * BOX_WIDTH + "╗", blank,
           "║" + heading.center(BOX_WIDTH) + "║", blank,
           divider, blank]

    for i in range(len(sections)):
        for j in range(len(sections[i])):
            line = sections[i][j]

            # Center the Total Songs / Total Plays line
            if i == 0 and j == 0:
                line = line.center(inner)

            box.extend(box_row(line))

        box.append(blank)

        if i < len(sections) - 1:
            box.append(divider)
            box.append(blank)

    box.append("╚" + "═" * BOX_WIDTH + "╝")
    return box


def show_summary_box(sections):
    """Print the box in the middle of the screen."""
    margin = " " * ((WIDTH - BOX_WIDTH - 2) // 2)

    print()
    for line in build_box(sections):
        print(margin + line)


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

def export_summary_menu():
    """
    Display the music summary and automatically export it to summary.txt.
    """
    sections = compute_summary_sections()

    # Display the summary
    show_summary_box(sections)

    # Export the same summary
    export_summary(sections)

    input("\nPress Enter to return to the Main Menu...")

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
