from pico2d import *

open_canvas()
background=load_image('TUK_GROUND.png')
character=load_image('animation_sheet.png')
running = True
frame=0
x,y=400,300


while running:
    clear_canvas()
    background.draw(400, 300,800,600)
    character.clip_draw(frame*100,100,100,100,x,y)
    update_canvas()
    frame = (frame + 1) % 8
    delay(0.05)
close_canvas()

