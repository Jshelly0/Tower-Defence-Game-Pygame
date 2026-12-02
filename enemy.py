import pygame
class enemy():
    def __init__(self, health, enemyColour, enemySizeRadious, xPosEnemy, yPosEnemy):
        self.health = health
        self.enemyColour = enemyColour
        self.enemySizeRadious = enemySizeRadious
        self.xPosEnemy = xPosEnemy
        self.yPosEnemy = yPosEnemy
        
    def draw(self, surface):
        pygame.draw.circle(surface, self.enemyColour, (self.xPosEnemy, self.yPosEnemy), self.enemySizeRadious)
        
    def update(self, surface, xPosEnemyChanged, yPosEnemyChanged):
        self.xPosEnemy = xPosEnemyChanged
        self.yPosEnemy = yPosEnemyChanged
        
def enemyPathing(map):
    pathForEnemy = []
    for i in range(len(map)):
        for j in range(len(map[i])):
            if map[i][j] == 1:
                pathForEnemy.append([i, j])
                
def runEnemyPath(enemy, surface):
    enemy.update(surface, )
    

