import pygame
import random
import sqlite3

WIDTH = 600
HEIGHT = 400
FPS = 30


RED = (255, 0, 0)
BLUE = (0, 191, 255)
MIDBLUE = (25, 25, 112)
BLACK = (0, 0, 0)
MEDIUMAQUAMARINE = (102, 205, 170)
CADETBLUE = (95, 158, 160)
DARK = (47, 79, 79)
SIENA = (160, 82, 45)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 224)
DARKYELLOW = (189, 183, 107)
DIM = (105, 105, 105)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My_game")
clock = pygame.time.Clock()

class Game_object:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.size = 40
        self.surface = pygame.Surface((self.size, self.size))
        self.surface.fill(self.color)
        self.jumping = False
        self.jump_height = 0
        self.floor_y = y
        self.move_left = False
        self.move_right = False
        self.score = 0
        self.start_x = x
        self.start_y = y 
        


    def draw(self, screen):
        screen.blit(self.surface, (self.x, self.y))
    def jump(self):
        if not self.jumping:
            self.jumping = True
            self.jump_height = 0
    def update(self):
        if self.move_left:
            self.x -= 5
        if self.move_right:
            self.x += 5
        if self.jumping:
            self.x += 2
            self.jump_height += 6
            self.y = self.floor_y - self.jump_height
            if self.jump_height >= 80:
                self.jumping = False
        else:
            if self.jump_height > 0:
                self.jump_height -= 6
                self.y = self.floor_y - self.jump_height
                if self.jump_height <= 0:
                    self.jump_height = 0
                    self.y = self.floor_y
    def reset(self):
        self.x = self.start_x
        self.y = self.start_y
        self.jumping = False
        self.jump_height = 0
        self.move_left = False
        self.move_right = False
        self.score = 0


class Floor:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.width = WIDTH
        self.height = 150
        self.surface = pygame.Surface((self.width, self.height))
        self.surface.fill(self.color)
    def draw(self, screen):
        screen.blit(self.surface, (self.x, self.y))

class Enemy_top:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.size = 40
        self.active = True
        self.surface = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        vert = [(0, 0), (self.size, 0), (self.size // 2, self.size)]
        pygame.draw.polygon(self.surface, self.color, vert)
    def draw(self, screen):
        if self.active:
            screen.blit(self.surface, (self.x, self.y))
    def move(self, speed):
        if self.active:
            self.x -= speed
            if self.x <= 0:
                self.active = False
                return True
            return False
    def repeat(self, x, y):
        self.x = x
        self.y = y
        self.active = True
        self.surface = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        vert = [(0, 0), (self.size, 0), (self.size // 2, self.size)]
        pygame.draw.polygon(self.surface, self.color, vert)

class Enemy_bottom:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color 
        self.size = 30
        self.active = True
        self.surface = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        vert = [(0, self.size), (self.size, self.size), (self.size // 2, 0)]
        pygame.draw.polygon(self.surface, self.color, vert)
    def draw(self, screen):
        if self.active:
            screen.blit(self.surface, (self.x, self.y))
    def move(self, speed):
        if self.active:
            self.x -= speed
            if self.x <= 0:
                self.active = False
                return True
            return False
    def repeat(self, x, y):
        self.x = x
        self.y = y
        self.active = True
        self.surface = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        vert = [(0, self.size), (self.size, self.size), (self.size // 2, 0)]
        pygame.draw.polygon(self.surface, self.color, vert)

class Enemy_bottom_2:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color 
        self.size = 30
        self.active = True
        self.surface = pygame.Surface((self.size * 2, self.size), pygame.SRCALPHA)
        vert_1 = [(0, self.size), (self.size // 2, 0), (self.size, self.size)]
        pygame.draw.polygon(self.surface, self.color, vert_1)
        vert_2 = [(self.size, self.size), (self.size * 1.5, 0), (self.size * 2, self.size)]
        pygame.draw.polygon(self.surface, self.color, vert_2)
    def draw(self, screen):
        if self.active:
            screen.blit(self.surface, (self.x, self.y))
    def move(self, speed):
        if self.active:
            self.x -= speed
            if self.x <= 0:
                self.active = False
                return True
            return False
    def repeat(self, x, y):
        self.x = x
        self.y = y
        self.active = True
        self.surface = pygame.Surface((self.size * 2, self.size), pygame.SRCALPHA)
        vert_1 = [(0, self.size), (self.size // 2, 0), (self.size, self.size)]
        pygame.draw.polygon(self.surface, self.color, vert_1)
        vert_2 = [(self.size, self.size), (self.size * 1.5, 0), (self.size * 2, self.size)]
        pygame.draw.polygon(self.surface, self.color, vert_2)




    
def collision(object_1, object_2):
    border_1  = pygame.Rect(object_1.x, object_1.y, object_1.size, object_1.size)
    if object_2.surface.get_width() > object_2.size:
        border_2 = pygame.Rect(object_2.x, object_2.y, object_2.size * 2, object_2.size)
    else:
        border_2 = pygame.Rect(object_2.x, object_2.y, object_2.size, object_2.size)





    return border_1.colliderect(border_2)
              

class Button:
    def __init__(self, x, y, width, height, color, text, text_color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.text = text
        self.text_color = text_color
        self.font = pygame.font.Font(None, 36)
        self.rect = pygame.Rect(x, y, width, height)
    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        pygame.draw.rect(screen, self.text_color, self.rect, 2)
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

class Input_box:
    def __init__(self, x, y, width, height, color, text_color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.text = ""
        self.text_color = text_color
        self.font = pygame.font.Font(None, 36)
        self.rect = pygame.Rect(x, y, width, height)
    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)        
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.key == pygame.K_RETURN:
                return True
            else:
                self.text += event.unicode
        return False


    def get_text(self):
        return self.text

class Database:
    def __init__(self):
        self.connection = sqlite3.connect('game.db')
        self.cursor = self.connection.cursor()
        self.create_table()
    def create_table(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS players(
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            name TEXT NOT NULL,
                            score INTEGER NOT NULL
                            )''')
        self.connection.commit()
    def add_score(self, name, score):
        self.cursor.execute(
            "INSERT INTO players (name, score) VALUES (?, ?)",
            (name, score) 
        )
        self.connection.commit()
    def get_five(self):
        self.cursor.execute(
            "SELECT name, score FROM players ORDER BY score DESC LIMIT 5"

        )
        return self.cursor.fetchall()
    
class Slider:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.width = 100
        self.height = 20
        self.bg_color = (200, 200, 200)
        self.current = 0
        self.bg_rect = pygame.Rect(x, y, self.width, self.height)
        self.fill_rect = pygame.Rect(x, y, self.current, self.height)

    def draw(self, screen):
        pygame.draw.rect(screen, self.bg_color, self.bg_rect)
        if self.current > 0:
            pygame.draw.rect(screen, self.color, self.fill_rect)        
        pygame.draw.rect(screen, (0, 0, 0), self.bg_rect, 2)


    def update(self, count=1):
        self.current += count
        if self.current > self.width:
            self.current = self.width
        
        self.fill_rect.width = self.current

        return self.current >= self.width
    def reset(self):
        self.current = 0
        self.fill_rect.width = 0










        
game_object = Game_object(x = 100, y = HEIGHT-190, color = DIM)
floor = Floor(x = 0, y = HEIGHT-150, color = DARKYELLOW)
enemy_top = Enemy_top(x = WIDTH - 100, y = 0, color=BLACK)
enemy_bottom = Enemy_bottom(x = WIDTH - 100, y = HEIGHT - 180, color = BLACK)
enemy_bottom_2 = Enemy_bottom_2(x = WIDTH, y = HEIGHT - 180, color = BLACK)
button = Button(x = (WIDTH // 2) - 50, y = (HEIGHT // 2) - 25, width=100, height=50, color=MEDIUMAQUAMARINE, text='RESET', text_color=BLACK)
input_box = Input_box(x = (WIDTH // 2) - 150, y = (HEIGHT // 2) - 100, width=300, height=50, color=BLUE, text_color=BLACK)
start = Button(x = (WIDTH // 2) - 50, y = (HEIGHT // 2), width=100, height=50, color=MEDIUMAQUAMARINE, text='START', text_color=BLACK)
speed = 5
db = Database()
slider = Slider(x = 450, y = 10, color=(255, 0, 0))


flag = True
status = "start"
player_name = ''

save = False

run = True
while run:
    clock.tick(FPS)

    for event in pygame.event.get():
        
        #ЗАКРЫТИЕ
        if event.type == pygame.QUIT:
            run = False


        #СТАТУС
        if status == 'start':
            if input_box.handle_event(event):
                if input_box.get_text():
                    player_name = input_box.get_text()
                    status = "game"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if start.rect.collidepoint(event.pos):
                        if input_box.get_text():
                            player_name = input_box.get_text()
                            status = "game"       
        if status == 'game':
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and status == 'game':
                    game_object.jump()
                if event.key == pygame.K_LEFT:
                    game_object.move_left = True
                if event.key == pygame.K_RIGHT:
                    game_object.move_right = True
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    game_object.move_left = False
                if event.key == pygame.K_RIGHT:
                    game_object.move_right = False
        if status == 'game_over':
            if not save:
                db.add_score(player_name, game_object.score)
                save = True

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if button.rect.collidepoint(event.pos):
                        status = 'start'
                        slider.reset()
                        game_object.reset()       
                        enemy_top.repeat(x = WIDTH - 100, y = 0)
                        enemy_bottom_2.repeat(x = WIDTH, y = HEIGHT - 180)
                        enemy_bottom.repeat(x = WIDTH, y = HEIGHT - 180)
                        save = False


    screen.fill(YELLOW)   

    font = pygame.font.Font(None, 36)

    if status == 'start':
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        screen.blit(overlay, (0, 0))
        input_box.draw(screen) 
        start.draw(screen)


    elif status == 'game':
        if game_object.score >= 200:
            screen.fill(SIENA)

        if enemy_top.move(speed):
            enemy_top.repeat(x = WIDTH - 100, y = 0)
        if flag:
            if enemy_bottom.move(speed):
                enemy_bottom_2.repeat(x = WIDTH, y = HEIGHT - 180)
                flag = False
        else:
            if enemy_bottom_2.move(speed):
                enemy_bottom.repeat(x = WIDTH, y = HEIGHT - 180)
                flag = True
        if collision(game_object, enemy_bottom):
            status = 'game_over'
        if collision(game_object, enemy_bottom_2):
            status = 'game_over'
        if collision(game_object, enemy_top):
            status = 'game_over'
        if slider.current == slider.width:
            status = 'game_over'
        game_object.update()
        game_object.score += 1


        game_object.draw(screen)
        enemy_top.draw(screen)
        enemy_bottom.draw(screen)
        enemy_bottom_2.draw(screen)
        floor.draw(screen)
        slider.update()
        slider.draw(screen)
        score_text = font.render(f"Метры: {game_object.score}", True, BLACK)
        player = font.render(f'Player: {player_name}', True, BLACK)
        screen.blit(player, (10, 35))
        screen.blit(score_text, (10, 10)) 

    elif status == 'game_over':
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        screen.blit(overlay, (0, 0))
        button.draw(screen)
        score_text = font.render(f"{player_name}: {game_object.score} м. ", True, BLACK)
        if slider.current >= slider.width:
            over_text = font.render(f'WIN', True, WHITE)
            screen.blit(over_text, ((WIDTH//2)-30, (HEIGHT//2)-100))
        else:
            over_text = font.render(f'GAME_OVER', True, WHITE)
            screen.blit(over_text, ((WIDTH//2)-70, (HEIGHT//2)-100))            
        screen.blit(score_text, (10, 10))
        top = db.get_five()
        y = 0
        for i, (name, score) in enumerate(top, 1):
            text = font.render(f"{name}:   {score} с. ", True, BLACK)
            screen.blit(text, (WIDTH//2 - 100, HEIGHT//2 + 50 + y))
            y += 30



       
    pygame.display.flip()
pygame.quit()



