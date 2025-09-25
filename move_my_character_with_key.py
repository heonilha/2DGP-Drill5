from pico2d import *

open_canvas()
background=load_image('TUK_GROUND.png')
character=load_image('animation_sheet.png')

running = True
dir_x = 0
dir_y=0
frame=0
x,y=400,300

def handle_events():
    global running, dir_x, dir_y
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                dir_x += 1
            elif event.key == SDLK_LEFT:
                dir_x -= 1
            elif event.key == SDLK_UP:
                dir_y += 1
            elif event.key == SDLK_DOWN:
                dir_y -= 1
            elif event.key == SDLK_ESCAPE:
                running = False
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                dir_x -= 1
            elif event.key == SDLK_LEFT:
                dir_x += 1
            elif event.key == SDLK_UP:
                dir_y -= 1
            elif event.key == SDLK_DOWN:
                dir_y += 1


while running:
    clear_canvas()
    background.draw(400, 300,800,600)
    character.clip_draw(frame*100,100,100,100,x,y)
    update_canvas()
    handle_events()
    x += dir_x * 5
    y += dir_y * 5
    x = max(30, min(x, 770))
    y = max(30, min(y, 570))
    frame = (frame + 1) % 8
    delay(0.05)
close_canvas()

