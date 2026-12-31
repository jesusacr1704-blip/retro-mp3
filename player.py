import time
print ("iniciando reproductor")
import pygame
pygame.mixer.init()
pygame.mixer.music.load(r"C:\Users\Usuario\Music\music 2.0")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    time.sleep(1)