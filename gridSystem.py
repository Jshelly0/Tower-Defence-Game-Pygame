import pygame, defVars



class grid():
    def __init__(self, xPosTile, yPosTile, tileColour, tileSize, tileBoarderThickness, tileBoarderColour):
        self.xPosTile = xPosTile
        self.yPosTile = yPosTile
        self.tileColour = tileColour
        self.tileSize = tileSize
        self.tileBoarderSize = tileBoarderThickness
        self.tileBoarderColour = tileBoarderColour
        self.rect = pygame.Rect(xPosTile, yPosTile, tileSize, tileSize)


    def draw(self, surface):
        pygame.draw.rect(surface, self.tileColour, (self.xPosTile, self.yPosTile, self.tileSize, self.tileSize))
        pygame.draw.rect(surface, self.tileBoarderColour, (self.xPosTile, self.yPosTile, self.tileSize, self.tileSize), defVars.tileBoarderThickness)

def gridDraw(gridSize, tileSize, tileColour): #Making all the objects into one
    totalGrid = [] #This is all the grid objects
    for i in range(gridSize):
        for j in range(gridSize):
            totalGrid.append(grid(j * tileSize, i * tileSize, tileColour, tileSize, defVars.tileBoarderThickness, defVars.tileBoarderColour))
    return totalGrid
    


        
