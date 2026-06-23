import pygame
pygame.init() #pygame initialization 
win = pygame.display.set_mode((500,500)) #for window display
pygame.display.set_caption("Nusa's Pygame Version")
x = 25
y = 40
width = 40 
height = 60
vel = 5 
isJump = False
jumpCount = 10 
running = True # for the screen to remain ON until user clicks Cross 
while running: #main game loop for all of the video games from pack-man to the gta five 
    pygame.time.delay(100)

    for event in pygame.event.get(): #for loop for one click 
        if event.type == pygame.QUIT:
            running = False 
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and x > vel: # it stops at the very edge of the screen, when 10>5 like it keeps on moving to the left until the condition satisfies
        x -= vel 
    if keys[pygame.K_RIGHT] and x < 500- width - vel:
        x += vel   
    if not(isJump):    
        if keys[pygame.K_UP] and y > vel :
            y -= vel
        if keys[pygame.K_DOWN] and y < 500 - height - vel:
            y += vel
        if keys[pygame.K_SPACE]:
            isJump = True   
    else:
        if jumpCount >= -10:
            neg = 1
            if jumpCount < 0: 
                neg = -1 
            y -= (jumpCount ** 2)* 0.5 
            jumpCount -= 1
        else:
            isJump = False
            jumpCount = 10               
    win.fill((0,0,0)) # as new rectangles were being drawn over the old rectangles so we are making sure before the new rectangles win ereases the white board and moves the rectangle
    pygame.draw.rect(win,(255,255,245), (x,y,width,height))
    pygame.display.update()  

pygame.quit()            