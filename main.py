import pygame
pygame.init() #pygame initialization 
win = pygame.display.set_mode((500,500)) #for window display
pygame.display.set_caption("First pygame")
x = 25
y = 40
width = 40 
height = 60
vel = 5 

running = True # for the screen to remain ON until user clicks Cross 
while running: #main game loop for all of the video games from pack-man to the gta five 
    pygame.time.delay(100)

    for event in pygame.event.get(): #for loop for one click 
        if event.type == pygame.QUIT:
            running = False 
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x -= vel 
    if keys[pygame.K_RIGHT]:
        x += vel   
    if keys[pygame.K_UP]:
        y -= vel
    if keys[pygame.K_DOWN]: 
       y += vel
    win.fill((0,0,0)) #filling the rectangles so that new rectangles are not drawn over the old rectangle, making it our bg color
    pygame.draw.rect(win,(255,255,245), (x,y,width,height))
    pygame.display.update()  

pygame.quit()            