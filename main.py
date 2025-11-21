import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame

def play_music(folder, song_n):

    file_path = os.path.join(folder, song_n)

    if not os.path.exists(file_path):
        print("File Not Found!!")
        return

    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()

    print(f"\nNow Playing: {song_n}")
    print("Commands: [P]ause, [R]esume, [S]top")

    while True:
        command = input("> ").upper()

        if command == "P":
            pygame.mixer.music.pause()
            print("Paused!!")
        elif command == "R":
            pygame.mixer.music.unpause()
            print("Resumed!!")
        elif command == "S":
            pygame.mixer.music.stop()
            print("Stopped!!")
            return
        else:
            print("Invalid Command")

def main():
    try:
        pygame.mixer.init()
    except pygame.error as e:
        print("Audio Initialiazation Failed!! ", e)
        return

    folder = "music"

    if not os.path.isdir(folder):
        print(f"Folder '{folder}' not found!!")
        return

    mp3_files = [file for file in os.listdir(folder) if file.endswith(".mp3")]

    if not mp3_files:
        print("No .mp3 files found!!")
        return

    while True:
        print("*** Mp3 Player ***")
        print("My Song List:")

        for index, song in enumerate(mp3_files, start=1):
            print(f"{index}. {song}")

        choice_in = input("\nEnter the song # to play (or 'Q' to quit): ")

        if choice_in.upper() == "Q":
            print("Bye!!")
            break

        if not choice_in.isdigit():
            print("Enter a valid number")
            continue

        choice = int(choice_in) - 1

        if 0 <= choice < len(mp3_files):
            play_music(folder, mp3_files[choice])
        else:
            print("Invalid choice!!")

if __name__ == "__main__":
    main()