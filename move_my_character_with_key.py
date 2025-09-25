from pico2d import *

open_canvas()
background=load_image('TUK_GROUND.png')
character=load_image('animation_sheet.png')

running = True
dir=0
frame=0
x,y=400,90

def handle_events():
    global running, dir
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                dir += 1
            elif event.key == SDLK_LEFT:
                dir -= 1
            elif event.key == SDLK_ESCAPE:
                running = False
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                dir -= 1
            elif event.key == SDLK_LEFT:
                dir += 1
    pass


while running:
    clear_canvas()
    background.draw(400, 300,800,600)
    character.clip_draw(frame*100,100,100,100,x,y)
    update_canvas()
    handle_events()
    x += dir * 5
    frame = (frame + 1) % 8
    delay(0.05)
close_canvas()

