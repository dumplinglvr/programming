"""
MOODIFY - Music Battle

"""
import os
import random

WIDTH = 120
BOX_WIDTH = 60
ROUNDS = 5    
POINTS = [3, 2, 1]

# get folder location
folder = os.path.dirname(os.path.abspath(__file__))

# file locations
song_file = os.path.join(folder, "songs.txt")
score_file = os.path.join(folder, "battle_scores.txt")

# display box
def show_box(heading, description, lines=None):

    print()
    print(("╔" + "═" * BOX_WIDTH + "╗").center(WIDTH))
    print(("║" + heading.center(BOX_WIDTH) + "║").center(WIDTH))
    print(("╠" + "═" * BOX_WIDTH + "╣").center(WIDTH))
    print(("║" + description.center(BOX_WIDTH) + "║").center(WIDTH))

    if lines is not None:
        print(("╠" + "═" * BOX_WIDTH + "╣").center(WIDTH))

        for line in lines:
            row = line[:BOX_WIDTH - 2]
            print(("║ " + row.ljust(BOX_WIDTH - 2) + " ║").center(WIDTH))

    print(("╚" + "═" * BOX_WIDTH + "╝").center(WIDTH))
    print()

# input validation

def ask_option ():

    choice = input("Enter your preferred song (1 or 2): ").strip()

    while choice not in ["1", "2"]:
        
        print("✘ Invalid choice! Please choose 1 or 2.")
        choice = input("Enter your preferred song (1 or 2): ").strip()

    return choice

def ask_yes_no(prompt):

    answer = input(prompt).strip().upper()

    while answer not in ["Y", "N"]:

        print("✘ Please enter Y or N.")
        answer = input(prompt).strip().upper()

    return answer == "Y"

# read all songs from song.txt
def load_songs():
    songs = []

    if os.path.exists(song_file):

        with open(song_file, "r") as file:
            
            for line in file:

                data = line.strip().split(",")

                if len(data)>= 4 and data[0] != "Song ID":
                    songs.append(data)

    return songs

# read battle scores from battle_scores.txt
def load_scores():
    scores = {}

    if os.path.exists(score_file):

        with open(score_file, "r") as file:

            for line in file:

                data = line.strip().split(",")

                # skip blank or incomplete lines
                if len(data) >= 2 and data[1].isdigit():
                    scores[data[0]] = int(data[1])

    return scores

# write all scores back to battle_scores.txt
def save_scores(scores):

    try:
        with open(score_file, "w") as file:

            for song_id in scores:
                file.write(song_id + "," + str(scores[song_id]) + "\n")

        return True

    except OSError:
        return False

# add the podium points of this battle to the saved scores
def add_scores(podium):

    scores = load_scores()

    for item in podium:
        song_id = item[0]
        points = item[2]

        scores[song_id] = scores.get(song_id, 0) + points

    if save_scores(scores):
        return scores

    return None

# show one round 
def show_round (round_num, song, challenger):

    show_box(
        "♫ ROUND " + str(round_num) + " of " + str(ROUNDS) + " ♫", "Which song do you like more?",
        [
            "[1] " + song[1],  "      by " + song[2] + " (" + song[3] + ")",
            "",
            "- - - - - -  V S  - - - - - -".center(BOX_WIDTH - 2),
            "",
            "[2] " + challenger[1],
            "      by " + challenger[2] + " (" + challenger[3] + ")"
        ]
    )

# play rounds and return winner
def play_battle(songs):

    show_box(
        "♪ STEP 1 : Make Your Choice", "Pick your favourite. The winner continues!"
    )

    # shuffle songs
    random.shuffle(songs)

    song = songs[0]
    wins = 0
    history = []
    round_wins = {}   

    for round_number in range(1, ROUNDS + 1):

        # new song every round
        challenger = songs[round_number]
        show_round(round_number, song, challenger)
        choice = ask_option()

        if choice == "1":
            winner = song
            loser = challenger
            wins += 1

        else:
            winner = challenger
            loser = song
            song = challenger
            wins = 1

        # count the round for the winner
        round_wins[winner[0]] = round_wins.get(winner[0], 0) + 1

        print("\n✔", winner[1], "wins!", "★" * wins)

        history.append("Round" + str(round_number) + ": " + winner[1] + " beat " + loser [1])

    return song, wins, history, round_wins

# msg depending on winning streak
def get_message(wins):

    if wins == ROUNDS:
        return "Perfect run - Nobody could beat it!"
    elif wins >= 3:
        return "Unstoppable - " + str(wins) + " wins in a row!"
    else:
        return "Your fav of the day!"

# rank the songs and give points 
def get_podium(songs, round_wins, champion):

    ranking = []

    for song in songs:

        if song[0] in round_wins:
            is_champion = 0

            if song[0] == champion[0]:
                is_champion = 1

            ranking.append([is_champion, round_wins[song[0]], song])

    # sort by champion first then songs by num of rounds won
    ranking.sort(reverse=True)

    # give points to the top songs
    podium = []

    for i in range(min(len(POINTS), len(ranking))):
        song = ranking[i][2]
        podium.append([song[0], song[1], POINTS[i]])  

    return podium

# show the top 5 songs with the highest battle score
def show_leaderboard(songs, scores):

    ranking = []

    for song in songs:
        if song[0] in scores:
            ranking.append([scores[song[0]], song[1], song[2]])

    # highest score first
    ranking.sort(reverse=True)

    lines = []

    for i in range(min(5, len(ranking))):
        lines.append("#" + str(i + 1) + "  " + ranking[i][1] +
                     " - " + ranking[i][2] + "  (" + str(ranking[i][0]) + " pts)")

    show_box("♫ TOP BATTLE SONGS ♫", "All-time battle points.", lines)

def show_champion(champion, wins, history, round_wins, songs):

    show_box("♫ BATTLE RESULTS ♫", "How every round went.", history)

    show_box ("♪ STEP 2 : Champion", get_message(wins),
              [
                "Title  : " + champion[1],
                "Artist : " + champion[2],
                "Genre  : " + champion[3],
                "Streak : " + str(wins) + " wins"
              ])

    # rank the songs and give points
    podium = get_podium(songs, round_wins, champion)

    lines = []

    for i in range(len(podium)):
        lines.append("#" + str(i + 1) + "  " + podium[i][1] + "  (+" + str(podium[i][2]) + " pts)")

    show_box("♫ BATTLE PODIUM ♫", "Points earned in this battle.", lines)

    # save the points
    scores = add_scores(podium)

    if scores is None:
        print("✘ Unable to save the scores to battle_scores.txt!")

    else:
        print("✔ Points saved!")
        print("✔ Total battle score of", champion[1] + ":", scores[champion[0]])

        show_leaderboard(songs, scores)


def music_battle():

    while True:

        print()
        print("=" * 51 + " ⚑ MUSIC BATTLE ⚑ " + "=" * 51)

        songs = load_songs()

        if len(songs) < ROUNDS + 1:
            print("\n✘ You need at least", ROUNDS + 1, "songs to start a battle!")
            input("\nPress Enter to return to the Main Menu...")
            return

        champion, wins, history, round_wins = play_battle(songs)

        show_champion(champion, wins, history, round_wins, songs)

        if not ask_yes_no("\nBattle again? (Y/N): "):

            print("\nReturning to Main Menu...")
            break

if __name__ == "__main__":
    music_battle()