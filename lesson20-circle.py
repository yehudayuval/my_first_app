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
CIRCLE1 = [250, 100]
CIRCLE2 = [250, 150]
CIRCLE3 = [250, 200]

# Set up the drawing window
screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption("Making Circles")



# Fill the background with white
screen.fill(WHITE)
pygame.draw.circle(screen, YELLOW, CIRCLE3, 200)
pygame.draw.circle(screen, GREEN, CIRCLE2, 150)
pygame.draw.circle(screen, RED, CIRCLE1, 100)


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
