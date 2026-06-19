# Simple pygame program

# Import and initialize the pygame library
import pygame
pygame.init()
import sys
import os

FPS = 60
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 340

# Set up the drawing window
screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption("Loading image as background")



# Fill the background with white
my_background=pygame.image.load(os.path.join("images","BB1blSho.jfif"))
screen.blit(my_background,(0,0))

pygame.display.flip()

clock=pygame.time.Clock()

running=True
# Main loop of game
while running:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
            
            

# When ending the loop quit the program
pygame.quit()
sys.exit()
