from pygame import *
init()
window_size = 380, 380
window = display.set_mode(window_size)
clock = time.Clock()

rect = Rect(0, 0, 100, 100)
rect_speed = 5

while True:
    for e in event.get():
        if e.type == QUIT:
            quit()

    draw.rect(window, (255, 0, 0), rect)

    keys = key.get_pressed()
    if keys[K_w]:
        rect.y -= rect_speed
    if keys[K_s]:
        rect.y += rect_speed
    if keys[K_a]:
        rect.x -= rect_speed
    if keys[K_d]:
        rect.x += rect_speed

    display.update()
    clock.tick(60)