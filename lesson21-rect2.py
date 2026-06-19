# Simple pygame program

# Import and initialize the pygame library
import pygame
pygame.init()
import sys
import os
import random

WHITE=(255,255,255)

FPS = 30
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
F16_WIDTH = 200
F16_HEIGHT = 100
CLOUD01_WIDTH = 200
CLOUD01_HEIGHT = 200
CLOUD02_WIDTH = 150
CLOUD02_HEIGHT = 150
CLOUD03_WIDTH = 150
CLOUD03_HEIGHT = 150
CLOUD04_WIDTH = 250
CLOUD04_HEIGHT = 250

x_image = 100
y_image = 100
x_cloud01 = 50
y_cloud01 = 100
x_cloud02 = 600
y_cloud02 = 100
x_cloud03 = 330
y_cloud03 = 50
x_cloud04 = 300
y_cloud04 = 160
i=0
plane_velocity = 2
hit_times = 0
last_hit = True

def update_screen():
    global i, x_cloud01, y_cloud01, x_cloud02, y_cloud02
    global x_cloud03, y_cloud03, x_cloud04, y_cloud04
    
        
    x_cloud01 -= plane_velocity
    x_cloud02 -= plane_velocity
    x_cloud03 -= plane_velocity
    x_cloud04 -= plane_velocity
    
    if x_cloud01<-200:
        y_cloud01=random.randint(50,250)
        x_cloud01=SCREEN_WIDTH

    if x_cloud02<-200:
        y_cloud02=random.randint(50,250)
        x_cloud02=SCREEN_WIDTH

    if x_cloud03<-200:
        y_cloud03=random.randint(50,250)
        x_cloud03=SCREEN_WIDTH

    if x_cloud04<-200:
        y_cloud04=random.randint(50,250)
        x_cloud04=SCREEN_WIDTH

    plane_velocity_text = VELOCITY_FONT.render("Velocity: " + str(plane_velocity), 1, WHITE)        
    time_of_hit_text = VELOCITY_FONT.render("times of hit: " + str(hit_times), 1, WHITE)        
        
    # Fill the background   
    screen.fill((218, 237, 244))
    screen.blit(small_cloud01,(x_cloud01,y_cloud01))
    screen.blit(small_cloud02,(x_cloud02,y_cloud02))
    screen.blit(small_f16,(x_image,y_image))
    screen.blit(small_cloud03,(x_cloud03,y_cloud03))
    screen.blit(small_cloud04,(x_cloud04,y_cloud04))
    screen.blit(plane_velocity_text,(20,SCREEN_HEIGHT-70))
    screen.blit(time_of_hit_text,(300,SCREEN_HEIGHT-70))
    
    pygame.display.update() 

def load_images():
    global my_f16, small_f16, cloud01, small_cloud01
    global cloud02, small_cloud02, cloud03, small_cloud03
    global cloud04, small_cloud04
    
    my_f16=pygame.image.load(os.path.join("images","f16-03.png"))
    small_f16 = pygame.transform.scale(my_f16,(F16_WIDTH,F16_HEIGHT))

    cloud01=pygame.image.load(os.path.join("images","cloud-01.png"))
    small_cloud01 = pygame.transform.scale(cloud01,(CLOUD01_WIDTH,CLOUD01_HEIGHT))

    cloud02=pygame.image.load(os.path.join("images","cloud-02.png"))
    small_cloud02 = pygame.transform.scale(cloud02,(CLOUD02_WIDTH,CLOUD02_HEIGHT))

    cloud03=pygame.image.load(os.path.join("images","cloud-03.png"))
    small_cloud03 = pygame.transform.scale(cloud03,(CLOUD03_WIDTH,CLOUD03_HEIGHT))

    cloud04=pygame.image.load(os.path.join("images","cloud-04.png"))
    small_cloud04 = pygame.transform.scale(cloud04,(CLOUD04_WIDTH,CLOUD04_HEIGHT))


#***********  main program   ***************
# Set up the drawing window
screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption("The game of yehuda")

VELOCITY_FONT = pygame.font.SysFont('comicsans', 40)

load_images()

clock=pygame.time.Clock()

running=True
# Main loop of game
while running:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                y_image -= 10
                if y_image<=10:
                    y_image=20
            elif event.key == pygame.K_DOWN:
                y_image += 10
                if y_image>=SCREEN_HEIGHT-100:
                    y_image=SCREEN_HEIGHT-100
            elif event.key == pygame.K_RIGHT:
                x_image += 10
                if x_image>=SCREEN_WIDTH-200:
                    x_image=SCREEN_WIDTH-200
            elif event.key == pygame.K_LEFT:
                x_image -= 10
                if x_image<=20:
                    x_image=20
            elif event.key == pygame.K_v:
                plane_velocity += 1
                if plane_velocity > 7:
                    plane_velocity = 7
            elif event.key == pygame.K_c:
                plane_velocity -= 1
                if plane_velocity < 2:
                    plane_velocity = 2
    update_screen()
    f16 = pygame.Rect(x_image, y_image, F16_WIDTH, F16_HEIGHT)
    cloud04 = pygame.Rect(x_cloud04, y_cloud04, CLOUD04_WIDTH, CLOUD04_HEIGHT)
    if f16.colliderect(cloud04):
        if last_hit:
            hit_times += 1
            last_hit = False
    else:
        last_hit = True
   
     
# When ending the loop quit the program
pygame.quit()
sys.exit()
