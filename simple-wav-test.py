import pygame

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("sample.wav")
pygame.mixer.music.play(0)

while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)
