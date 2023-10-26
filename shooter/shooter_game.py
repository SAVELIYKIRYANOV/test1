from pygame import *
from random import randint

window = display.set_mode((700, 500))
display.set_caption("Shooter")
background = transform.scale(image.load('galaxy.jpg'), (700, 500))
clock = time.Clock()
FPS = 60
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
class GameSprite(sprite.Sprite):
    def __init__(self, i, p_x, p_y, p_speed, g_x, g_y):
        super().__init__()
        self.image = transform.scale(image.load(i), (g_x, g_y))
        self.speed = p_speed
        self.rect = self.image.get_rect()
        self.rect.x = p_x
        self.rect.y = p_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x < 634:
            self.rect.x += self.speed
    def fire(self):
        bul = Bullet('bullet.png', self.rect.centerx, self.rect.top, 5, 15, 20)
        Bullets.add(bul)
        
            

class Steroid(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 530:
            self.kill()

class Enemy(GameSprite):
    def res(self):
        self.speed = randint(1, 2)
        self.rect.y = -30
        self.rect.x = randint(100, 600)
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > 530:
            self.speed = randint(1, 2)
            self.rect.y = -30
            self.rect.x = randint(100, 600)
            lost = lost + 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y <= 0:
            self.kill()

da = False
Bullets = sprite.Group() 
Steroids = sprite.Group()
lost = 0
monsters = sprite.Group()
for i in range(5):
    monster = Enemy('ufo.png', randint(100, 600), randint(0, 100), randint(1, 2), 80, 50)
    monsters.add(monster)
player = Player('rocket.png', 0, 420, 5, 64, 80)
font.init()
font1 = font.SysFont('Arial', 36)
font2 = font.SysFont('Arial', 70)
text_reload = font1.render('Reload...', True, (255, 0, 0))
text_lose = font2.render('You Lose...', True, (255, 0, 0))
text_win = font2.render('You Win!', True, (255, 255, 255))
win = 0
fireSound = mixer.Sound('fire.ogg')
s = 0
time1 = 0
bul_fire = 0
bul_time = 0
finish = False
game = True
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if bul_fire < 5 and da != True:
                    player.fire()
                    fireSound.play()
                    bul_fire += 1
                else:
                    da = True
    if finish != True:
        
        window.blit(background, (0, 0))            
        time1 += 1
        if time1 >= 60:
            randik = randint(1, 2)
            time1 = 0
            if randik == 2:
                steroid = Steroid('asteroid.png', randint(100, 600), -30, 2, 80, 50)
                Steroids.add(steroid)
        text_lost = font1.render('Пропущено:' + str(lost), 1, (255, 255, 255))
        text_score = font1.render('Счёт:' + str(win), 1, (255, 255, 255))
        window.blit(text_lost, (5, 60))
        window.blit(text_score, (5, 20))
        Steroids.update()
        Steroids.draw(window)
        Bullets.update()
        Bullets.draw(window)
        monsters.update()
        monsters.draw(window)
        player.update()
        player.reset()
        l = sprite.groupcollide(monsters, Bullets, False, True)
        for i in l:
            i.speed = randint(1, 2)
            i.rect.y = -50
            i.rect.x = randint(100, 600)
            win += 1
        if lost >= 3 or sprite.spritecollide(player, monsters, False):
            window.blit(text_lose, (220, 200))
            finish = True
        if win >= 10:
            finish = True
            window.blit(text_win, (220, 200))
        if sprite.spritecollide(player, Steroids, False):
            window.blit(text_lose, (220, 200))
            finish = True
        if da:
            window.blit(text_reload, (300, 470))
            bul_time += 1
            if bul_time > 180:
                da = False
                bul_time = 0
                bul_fire = 0
    else:
        s += 1
    if s == 300:
        lost = 0
        win = 0
        s = 0
        finish = False
        for i in monsters.sprites():
            i.res()
        Bullets.empty()
        player.rect.x = 400
        player.rect.y = 415
        bul_fire = 0
    clock.tick(FPS)
    display.update()