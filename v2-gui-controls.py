from os import *
from tkinter import *
from tkinter.filedialog import *
from pydub import *
import pygame
import shutil

window = Tk()
window.minsize(500, 500)

pygame.init()
pygame.mixer.init()

list_songs = []
shuffle = False
index = 0

def directorychooser():
    directory = askdirectory()
    chdir(directory)

    for files in listdir(directory):
        if files.endswith(".m4a") or files.endswith(".mp3") or files.endswith(".mp4"):
            list_songs.append(files)
            print(files)
    return convert_wav(directory, list_songs)

def convert_wav(directory, list_songs):
    list_new_songs = []
    directory = directory + "/cache"

    try:
        stat(directory)
        chdir(directory)
        for files in listdir(directory):
            if files.endswith(".wav"):
                list_new_songs.append(files)
    except:
        mkdir(directory)
        for i in list_songs:
            dst = name_song(i)
            list_new_songs.append(dst)
            sound = AudioSegment.from_mp3(i)
            sound.export(dst, format="wav")
            shutil.move(dst, directory)
        chdir(directory)

    return list_new_songs

def name_song(song):
    new_song = ""
    for i in song:
        if i != ".":
            new_song = new_song + i
        else:
            new_song = new_song + ".wav"
            break
    return new_song

def stop():
    pygame.mixer.music.stop()

def pause():
    pygame.mixer.music.pause()

def unpause():
    pygame.mixer.music.unpause()

def next_song():
    global index
    index += 1
    if index > len(playlist) - 1:
        index = 0
    pygame.mixer.music.load(playlist[index])
    pygame.mixer.music.play(0)

def previous_song():
    global index
    index -= 1
    if index < 0:
        index = len(playlist) - 1
    pygame.mixer.music.load(playlist[index])
    pygame.mixer.music.play(0)

def play_current():
    pygame.mixer.music.load(playlist[index])
    pygame.mixer.music.play(0)

playlist = directorychooser()

Button(window, width=5, height=3, text="Directory", command=directorychooser).pack()
Button(window, width=5, height=3, text="Play", command=play_current).pack()
Button(window, width=5, height=3, text="Pause", command=pause).pack()
Button(window, width=5, height=3, text="Resume", command=unpause).pack()
Button(window, width=5, height=3, text="Stop", command=stop).pack()
Button(window, width=5, height=3, text="Next", command=next_song).pack()
Button(window, width=5, height=3, text="Back", command=previous_song).pack()

window.mainloop()
