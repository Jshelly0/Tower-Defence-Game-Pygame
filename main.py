import pygame, gridSystem, defVars

pygame.init()
screen = pygame.display.set_mode((1400, 700))
clock = pygame.time.Clock()



        
# enemy1 = classes.enemy(10, enemyColour, enemySizeRadious, 0, 0)

totalGrid = gridSystem.gridDraw(defVars.gridSize, defVars.tileSize, defVars.tileColour)

running = True
while running:
    # dt is the time elapsed since the last frame in seconds
    dt = clock.tick(60) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1: #button 1 is left click
                for tile in totalGrid:
                    if tile.rect.collidepoint(event.pos):
                        clickedPoint = tile.xPosTile, tile.yPosTile
                        print(clickedPoint)

    screen.fill((30, 30, 30))

    for tile in totalGrid: #Draws the tiles
            tile.draw(screen)
    
    
    # enemy1.draw(screen)
    
    pygame.display.flip()

pygame.quit()


        


    
        
    