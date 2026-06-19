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
CENTER = [250, 250]

# Set up the drawing window
screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption("Making lines and geometric shapes")



# Fill the background with white
screen.fill(WHITE)
pygame.draw.line(screen, RED, [START_X,START_Y], [END_X,START_Y],5)
pygame.draw.line(screen, RED, [END_X,START_Y], [END_X,END_Y],5)
pygame.draw.line(screen, RED, [START_X,END_Y], [END_X,END_Y],5)
pygame.draw.line(screen, RED, [START_X,START_Y], [START_X,END_Y],5)
for i in range(0, 360, 10):
    degree = i * math.pi /180
    sin_y = RADIUS * math.sin(degree)
    cos_x = RADIUS * math.cos(degree)
    pygame.draw.line(screen, GREEN, [CENTER[0]-cos_x,CENTER[1]-sin_y], [CENTER[0]+cos_x,CENTER[1] + sin_y],4)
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
