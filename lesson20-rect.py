# Simple pygame program

# Import and initialize the pygame library
import pygame
pygame.init()
import sys
import math

FPS = 60
SCREEN_WIDTH = 700
SCREEN_HEIGHT = 500
START_X = 100
START_Y = 100
END_X = 400
END_Y = 400
RADIUS = 100

WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0) 
YELLOW = (255, 255, 0)
CENTER = [250, 250]
RECT1 = [250, 250, 100, 200]
RECT2 = [100, 250, 50, 100]
RECT3 = [100, 50, 150, 70]


# Set up the drawing window
screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption("Making rectagulares")



# Fill the background with white
screen.fill(WHITE)
pygame.draw.rect(screen, RED, RECT1)
pygame.draw.rect(screen, GREEN, RECT2)
pygame.draw.rect(screen, YELLOW, RECT3)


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
