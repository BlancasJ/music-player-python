from os import *
from tkinter import *
from tkinter.filedialog import *
from pydub import *
import pygame
import shutil

window = Tk()
window.minsize(500, 500)

list_songs = []
shuffle = False
index = 0

def directorychooser():
    directory = askdirectory()
    chdir(directory)

    for files in listdir(directory):
        if files.endswith(".mp3"):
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

def play(songs, index):
    pygame.init()
    pygame.mixer.init()
    pygame.mixer.music.load(songs[index])
    pygame.mixer.music.play()
    index += 1
    return index

def stop():
    pygame.mixer.music.stop()

def pause():
    pygame.mixer.music.pause()

def unpause():
    pygame.mixer.music.unpause()

playlist = directorychooser()

running = True
while running:
    answer = str(input("\nwrite 'play', 'stop', 'pause', 'unpause', or 'quit'\n"))
    if answer == 'play':
        index = play(playlist, index)
    elif answer == 'stop':
        stop()
    elif answer == 'pause':
        pause()
    elif answer == 'unpause':
        unpause()
    elif answer == 'quit':
        running = False
    else:
        print("\ninvalid command, try again\n")

window.mainloop()
