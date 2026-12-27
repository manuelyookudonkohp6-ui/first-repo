import pygame


def draw_player(position,screen):
    pygame.draw.rect(screen,"red",[position[0],position[1],30,30])

def initiate():
    pygame.init()
    width=1250
    height=750
    speed=30
    screen=pygame.display.set_mode((width,height))
    player_pos=pygame.Vector2(screen.get_width()/2,screen.get_height()/2)
    clock=pygame.time.Clock()
    running=True

    while running:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
            #choppy for spawn
                
            
        keys=pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            running=False
        screen.fill("black")
        draw_player(player_pos,screen)
        player_pos.x+=(keys[pygame.K_RIGHT]-keys[pygame.K_LEFT])*speed
        player_pos.y+=(keys[pygame.K_DOWN]-keys[pygame.K_UP])*speed
        #fluid for movement/motion
        

        pygame.display.flip()
        clock.tick(60)
    pygame.quit()




initiate()