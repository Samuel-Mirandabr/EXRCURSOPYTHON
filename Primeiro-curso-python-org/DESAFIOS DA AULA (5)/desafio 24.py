# Toca um arquivo de música usando pygame.
import pygame
pygame.init()
pygame.mixer.music.load('piloto.mp3')
pygame.mixer.music.play()
print("Tocando música... Pressione Ctrl+C no terminal para parar.")
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(0)
print("Música encerrada.")

#A música tocada é "Piloto" de João Gomes.
