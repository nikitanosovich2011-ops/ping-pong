from pygame import *

window=display.set_mode((700,500))
display.set_caption('Пинг-понг')
#background=transform.scale(image.load("фон.jpg"),(700,500))
back = (137, 225, 239)
a=0
b=0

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
        if keys[K_UP] and self.rect.y>-50:
            self.rect.y-=self.speed
        if keys[K_DOWN] and self.rect.y<400:
            self.rect.y+=self.speed

class Player1(Gamespite):
    def update(self):
        keys=key.get_pressed()
        if keys[K_w] and self.rect.y>0:
            self.rect.y-=self.speed
        if keys[K_s] and self.rect.y<350:
            self.rect.y+=self.speed



player1=Player1("прямоугольник.png",5,0,175,50,150)
player2=Player2("прямоугольник.png",5,650,175,50,200)
ball=Gamespite("tennis.png",7,317.5,217.5,65,65)
clock=time.Clock()#Создаем обьект часы,отслеживающий время
FPS=60




game=True
finish=False

while game:
    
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
        
    display.update()
    clock.tick(FPS)
