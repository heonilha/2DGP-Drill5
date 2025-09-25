from pico2d import *

open_canvas()
background=load_image('TUK_GROUND.png')
character=load_image('animation_sheet.png')
running = True

while running:
    clear_canvas()
    background.draw(400, 300,800,600)
    update_canvas()
close_canvas()

