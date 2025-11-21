import math
import random
import pygame
SCREEN_WIDTH= 800
SCREEN_HEIGHT= 500
PLAYER_START_X = 370 
PLAYER_START_Y=380
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX= 150
ENEMY_SPEED_X= 4
ENEMY_SPEED_Y=40
BULLET_SPEED_Y = 10
COLISION_DISTANCE =27
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
background = pygame.image.load('background.png')
pygame.display.set_caption("space invador")
icon = pygame.image.load('ufo.png')
playerX = PLAYER_START_X
playerY=PLAYER_START_Y
playerX_change = 0
enemyX = []
enemyY =[]
enemyX_change = []
enemyY_change=[]
num_of_enemies = 6