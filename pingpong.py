from pygame import *

window=display.set_mode((700,500))
display.set_caption('Пинг-понг')
background=transform.scale(image.load("фон.jpg"),(700,500))

game=True
finish=False

while game:
    
    for event1 in event.get():#Перебираем очереди  событий
        if event1.type==QUIT:
            game=False
    if finish!=True:
        window.blit(background,(0,0))
        
    display.update()