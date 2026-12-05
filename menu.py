"""
MOODIFY - Music Playlist Manager

"""

from add_song import add_song
from update_song import update_song
from display_playlist import display_playlist
from delete_song import delete_song
from log_listening import log_listening
from mood_recommendations import mood_recommendations

# FIXED WIDTH
WIDTH = 120
INDENT = 5

# LINE
def show_line():
    print("_" * WIDTH)
# BOX
BOX = 35

# MAIN MENU
def show_menu():

    print()
    print(" " * 2 + ("╔" + "═" * BOX + "╗").center(WIDTH))
    print(" " * 2 +("║" + "♫ MOODIFY ♪".center(BOX) + "║").center(WIDTH))
    print(" " * 2 +("║" + "YOUR MOOD · YOUR MUSIC".center(BOX) + "║").center(WIDTH))
    print(" " * 2 +("╚" + "═" * BOX + "╝").center(WIDTH))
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
                print("c")

            case "7":
                print("d")

            case "8":
                mood_recommendations()

            case "9":
                print("music_battle")

            case "10" :
                print("\nThank you for using Moodify!")
                break

            case _:
                print("\nInvalid choice. Please try again")


#START THE PROGRAM
main()

            
    
