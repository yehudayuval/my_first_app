# Simple pygame program

# Import and initialize the pygame library
import pygame
pygame.init()
import sys
import os
pygame.mixer.init()

FPS = 60
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

SOUND1 = "press_sound.wav"
SOUND2 = "click_error.wav"
SOUND3 = "select_click.wav"

# Set up the drawing window
screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption("The game of yehuda")



# Fill the background with white
screen.fill((218, 237, 244))
pygame.display.flip()

clock=pygame.time.Clock()

running=True
# Main loop of game
while running:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False    
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_s:
                pygame.mixer.music.load(os.path.join("images",SOUND1))
                pygame.mixer.music.play()
            elif event.key == pygame.K_a:
                pygame.mixer.music.load(os.path.join("images",SOUND2))
                pygame.mixer.music.play()
            elif event.key == pygame.K_d:
                pygame.mixer.music.load(os.path.join("images",SOUND3))
                pygame.mixer.music.play()
    pygame.display.update()
     
# When ending the loop quit the program
pygame.quit()
sys.exit()
