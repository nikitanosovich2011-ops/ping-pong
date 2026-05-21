from pygame import *
from random import *
font.init()

window=display.set_mode((700,500))
display.set_caption('Пинг-понг')
#background=transform.scale(image.load("фон.jpg"),(700,500))
back = (137, 225, 239)
a=randint(0,1)
b=randint(0,1)

class Gamespite(sprite.Sprite):
    def __init__(self,picture,speed,x,y,px,py):
        super().__init__()
        self.image=transform.scale(image.load(picture),(px,py))
        self.speed=speed
        self.rect=self.image.get_rect()#прямоугольник для проверки столкновения
        self.rect.x=x
        self.rect.y=y
    def reset(self):
        window.blit(self.image,(self.rect.x,self.rect.y))
class Player2(Gamespite):
    def update(self):
        keys=key.get_pressed()
        if keys[K_UP] and self.rect.y>0:
            self.rect.y-=self.speed
        if keys[K_DOWN] and self.rect.y<350:
            self.rect.y+=self.speed

class Player1(Gamespite):
    def update(self):
        keys=key.get_pressed()
        if keys[K_w] and self.rect.y>0:
            self.rect.y-=self.speed
        if keys[K_s] and self.rect.y<350:
            self.rect.y+=self.speed


font1=font.SysFont('Times new roman',36)
player1=Player1("прямоугольник.png",5,0,175,50,150)
player2=Player2("прямоугольник.png",5,650,175,50,150)
ball=Gamespite("tennis.png",7,317.5,217.5,65,65)
clock=time.Clock()#Создаем обьект часы,отслеживающий время
FPS=60
play1=0
play2=0
finish=False
c=0

game=True
while game:
    if finish==True:
        ball.rect.y=185
        ball.rect.x=285
    finish=False
    for event1 in event.get():#Перебираем очереди  событий
        if event1.type==QUIT:
            game=False
    if finish!=True:
        #window.blit(background,(0,0))
        window.fill(back)
        Gamespite.reset(player1)
        Gamespite.reset(player2)
        Gamespite.reset(ball)
        Player1.update(player1)
        Player2.update(player2)
        if a==0 and b==0:
            ball.rect.y+=3
            ball.rect.x+=3
        elif a==1 and b==0:
            ball.rect.y-=3
            ball.rect.x+=3
        elif a==0 and b==1:
            ball.rect.y+=3
            ball.rect.x-=3
        else:
            ball.rect.y-=3
            ball.rect.x-=3
        if ball.rect.y>450 or ball.rect.y<-10:
            a=1-a
        if ball.rect.x>650:
            finish=True
            play1+=1#забит гол игроку 2
        elif ball.rect.x<-10:
            finish=True
            play2+=1#забит гол игроку 1
        if sprite.collide_rect(ball, player1) or sprite.collide_rect(ball, player2):
            if c==0:
                a=1-a
                c=1
            else:
                b=1-b
                c=0
        win=font1.render(str(play1)+":"+str(play2) ,1,(118,30,16))
        window.blit(win,(335,0))
    display.update()
    clock.tick(FPS)
