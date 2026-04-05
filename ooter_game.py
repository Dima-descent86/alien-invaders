from pygame import *
from random import randint
font.init()
font2 = font.Font(None ,36)

win = font2.render('you win!',True,(245, 250, 0))
lose = font2.render('you lose!', True,(245, 5, 0))
font3 = font.Font(None ,36)

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')

img_back = 'galaxy.jpg'
img_hero = 'rocket.jpg'
img_enemy = 'ufo.png'
img_bullet = 'bullet.jpg'
score = 0
lost = 0
goal = 10
max_lost = 3

class  GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y,player_speed):
        sprite.Sprite.__init__(self)

        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed

        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class  Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        self.reset()
    def fire(self):
        bullet = Bullet(img_bullet,self.rect.centerx,self.rect.top,15,20,-15)
        bullets.add(bullet)

class  Enemy(GameSprite):
    def update(self): 
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_width:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost = lost + 1
        self.reset()

class  Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()


win_width = 700
win_height = 500
display.set_caption('Shooter')
window = display.set_mode((win_width, win_height))

galaxy = transform.scale(image.load('galaxy.jpg'), (700, 500))
rocket = Player('rocket.png',350, 450,40,40, 5)
enemy1 = Enemy('ufo.png',200, 20, 60,60,2)
enemy2 = Enemy('ufo.png',500, 20, 60,60,2)
enemy3 = Enemy('ufo.png',80, 20, 60,60,2)
enemy4 = Enemy('ufo.png',330, 20, 60,60,2)
enemy5 = Enemy('ufo.png',290, 20, 60,60,2)

enemies = sprite.Group()
enemies.add(enemy1)
enemies.add(enemy2)
enemies.add(enemy3)
enemies.add(enemy4)
enemies.add(enemy5)

bullets = sprite.Group()

finish = False
run = True
clock = time.Clock()
FPS = 60
while run:
    window.blit(galaxy,(0,0))
    enemies.draw(window)
    rocket.update()
    for e in event.get():
        if e.type == QUIT:
            run = False

    if not finish:
        window.blit(galaxy,(0,0))

    rocket.update()
    for enemy in enemies:
        enemy.update()

    clock.tick(FPS)
    display.update()