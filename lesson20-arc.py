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
pi=math.pi

BLUE = (0, 0, 255)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0) 
YELLOW = (255, 255, 0)
CENTER = [250, 250]
REC1 = [250, 250, 100, 200]
REC2 = [100, 250, 50, 100]
REC3 = [100, 50, 150, 70]
START_ANGLE1=0
END_ANGLE1=math.radians(360)
START_ANGLE2=math.radians(45)
END_ANGLE2=math.radians(135)
START_ANGLE3=math.radians(30)
END_ANGLE3=math.radians(150)

# Set up the drawing window
screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption("Making rectagulares")



# Fill the background with white
screen.fill(WHITE)
pygame.draw.arc(screen, RED, REC1, START_ANGLE1, END_ANGLE1)
pygame.draw.arc(screen, GREEN, REC2,0,2)
pygame.draw.arc(screen, YELLOW, REC3,0,pi)

pygame.draw.arc(screen, BLACK,[300, 75, 150, 125], 0, pi/2, 2)
pygame.draw.arc(screen, GREEN,[300, 75, 150, 125], pi/2, pi, 2)
pygame.draw.arc(screen, BLUE, [300, 75, 150, 125], pi,3*pi/2, 2)
pygame.draw.arc(screen, RED,  [300, 75, 150, 125], 3*pi/2, 2*pi, 2)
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
