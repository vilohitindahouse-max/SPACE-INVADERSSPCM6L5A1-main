import math
import random
import pygame 
Screen_width = 800
Screen_height = 500
player_start_x = 370
player_start_y = 380
enemy_start_y_min = 50
enemy_start_y_max = 150
enemy_speed_x = 4
enemy_speed_y = 40
bullet_speed_y = 10
collision_distace = 27
pygame.init()
screen = pygame.display.set_mode((Screen_width, Screen_height)) 
background = pygame.image.load("background.png")
pygame.display.set_caption("Space Invader")
icon = pygame.image.load("ufo.png")
pygame.display.set_icon(icon)
player_image = pygame.image.load("player.png")
player_x = player_start_x
player_y = player_start_y
player_xchange = 0
enemy_image = []
enemy_x = []
enemy_y = []
enemy_x_change = []
enemy_y_change = [] 
numberofenemies = 6
for i in range(numberofenemies):
    enemy_image.append(pygame.image.load("enemy.png"))
    enemy_x.append(random.randint(0,Screen_width - 64))
    enemy_y.append(random.randint(enemy_start_y_min, enemy_start_y_max))
    enemy_x_change.append(enemy_speed_x)
    enemy_y_change.append(enemy_speed_y)
bullet_img = pygame.image.load("bullet.png")
bulletx = 0
bullety = player_start_y
bullet_x_change = 0
bullet_y_change = bullet_speed_y
bullet_state = ("Ready")
score_value = 0
text_x = 10
text_y = 10
font = pygame.font.Font("freesansbold.ttf", 32)
over_font = pygame.font.Font("freesansbold.ttf", 64)
def show_score(x, y):
    score = font.render("score = "+ str(score_value), True,( 255,255,255))
    screen.blit(score,(x,y))
def game_over_text():
    over_text = over_font.render("game over  " True,( 255,255,255))
    screen.blit(over_text,(200,250))
def player(x , y):
    screen.blit(player_image, (x , y))
def enemy  (x , y, i):
    screen.blit(enemy_image[i],(x, y))
def fire_bullet(x,y):
    global bullet_state
    bullet_state = "Fire"
    screen.blit(bullet_img,(x + 16, y + 10))
def is_collision(enemyx, enemyy, bulletx, bullety):
    distance = math.sqrt((enemyx - bulletx)**2+(enemyy - bullety)**2)
    return distance < collision_distance
