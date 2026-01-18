import pygame
pygame.init()
screen=pygame.display.set_mode((400,500))
done=False
while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    pygame.draw.rect(screen,(100,50,50),(100,150,50,50))
    pygame.draw.circle(screen,(100,50,50),(250,250),10)
    pygame.draw.circle(screen,(100,50,50),(50,250),10,2)
    pygame.draw.polygon(screen,(100,50,50),[(100,100),(150,50),(200,100)])


    pygame.display.flip()