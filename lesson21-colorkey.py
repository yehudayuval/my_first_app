# Simple pygame program

# Import and initialize the pygame library
import pygame
pygame.init()
import sys
import os

FPS = 60
SCREEN_WIDTH = 700
SCREEN_HEIGHT = 500

WHITE = (255, 255, 255)
SKY_BLUE = (218, 237, 244)
YELLOW = (254, 242, 0)

# Set up the drawing window
screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption("Lesson21-colrkey")
missile1 = pygame.image.load(os.path.join("images","missile-03-yellow.jpg"))
missile2 = pygame.image.load(os.path.join("images","missile-03-yellow.jpg"))
missile11 = pygame.transform.scale(missile1,(150,50))
missile22 = pygame.transform.scale(missile2,(150,50))
missile22.set_colorkey(YELLOW)
magen_david = pygame.image.load(os.path.join("images","Star_of_David.png"))
magen_david.set_colorkey(WHITE)

# Fill the background with white
screen.fill(SKY_BLUE)
screen.blit(missile11,(100,100))
screen.blit(missile22,(100,300))
screen.blit(magen_david,(300,100))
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
