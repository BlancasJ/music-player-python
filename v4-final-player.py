import os
from tkinter import *
from tkinter.filedialog import askdirectory
import pygame

window = Tk()
window.title("DantMP Music Player")
window.minsize(500, 300)

pygame.init()
pygame.mixer.init()

songs = []
current_index = 0
shuffle = False

def choose_directory():
    global songs, current_index
    songs = []
    current_index = 0
    directory = askdirectory()
    if not directory:
        return
    os.chdir(directory)

    for file in os.listdir(directory):
        if file.endswith(".m4a") or file.endswith(".mp3") or file.endswith(".mp4"):
            songs.append(file)

    if len(songs) > 0:
        play_song(songs[current_index])

def play_song(song):
    pygame.mixer.music.load(song)
    pygame.mixer.music.play(0)

def play_current():
    if len(songs) > 0:
        play_song(songs[current_index])

def stop():
    pygame.mixer.music.stop()

def pause():
    pygame.mixer.music.pause()

def unpause():
    pygame.mixer.music.unpause()

def next_song():
    global current_index
    current_index += 1
    if current_index > len(songs) - 1:
        current_index = 0
    play_song(songs[current_index])

def previous_song():
    global current_index
    current_index -= 1
    if current_index < 0:
        current_index = len(songs) - 1
    play_song(songs[current_index])

Button(window, width=10, height=2, text="Directory", command=choose_directory).pack(pady=5)
Button(window, width=10, height=2, text="Play", command=play_current).pack(pady=2)
Button(window, width=10, height=2, text="Pause", command=pause).pack(pady=2)
Button(window, width=10, height=2, text="Resume", command=unpause).pack(pady=2)
Button(window, width=10, height=2, text="Stop", command=stop).pack(pady=2)
Button(window, width=10, height=2, text="Next", command=next_song).pack(pady=2)
Button(window, width=10, height=2, text="Back", command=previous_song).pack(pady=2)

window.mainloop()
