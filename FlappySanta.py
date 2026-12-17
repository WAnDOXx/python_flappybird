# Example file showing a circle moving on screen
import pygame
import random
import entities

# pygame setup
pygame.init()
screen = pygame.display.set_mode((720, 720))
clock = pygame.time.Clock()
running = True
dt = 0


def movepipes(pipes, speed, dt):
    for pipe in pipes:
        pipe.x -= speed * dt


def genpipes(pipes):
    if pipes[0].x <= -pipes[0].width:
        pipes.pop(0)
        
        lastpipe = pipes[-1]
        maxdiff = 1000
        
        #calculate the distance to bottom and top of screen
        lower = screen.get_height() - lastpipe.y - lastpipe.gap/2
        upper = lastpipe.y + lastpipe.gap/2
        
        if lower > maxdiff:
            lower = maxdiff
        if upper > maxdiff:
            upper = maxdiff
            
        new_y = random.randint(int(lastpipe.y - upper), int(lastpipe.y + lower))
        pipes.append(entities.pipe(lastpipe.x + 360, new_y))


def drawpipes(pipes):
    for pipe in pipes:
        pygame.draw.rect(
            screen, "GREEN", pygame.Rect(pipe.x, 0, pipe.width, pipe.y - pipe.gap / 2)
        )
        pygame.draw.rect(
            screen,
            "GREEN",
            pygame.Rect(
                pipe.x,
                pipe.y + pipe.gap / 2,
                pipe.width,
                screen.get_height() - (pipe.y + pipe.gap / 2),
            ),
        )


def moveplayer(player, dt, scale):
    player.v += g * dt

    if player.pos.y > screen.get_height() - scale / 2:
        player.pos.y = screen.get_height() - scale / 2
        player.v = 0
    elif player.pos.y < scale / 2:
        player.pos.y = scale / 2
        player.v = 0

    if keys[pygame.K_w] or keys[pygame.K_SPACE] or keys[pygame.K_UP]:
        player.v = -300
    player.pos.y += player.v * dt


g = 1000

player = entities.user(100, 0, 0)
player.pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

scale = 128
image = pygame.image.load("santa.png").convert_alpha()
santa = pygame.transform.scale(image, (scale * 2, scale))

pipe_speed = 250
pipes = [
    entities.pipe(720, random.randint(100, 620)),
    entities.pipe(720 + 360, random.randint(100, 620)),
    entities.pipe(720 + 360 * 2, random.randint(100, 620)),
]

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("white")
    screen.blit(santa, player.pos - pygame.Vector2(scale, scale / 2))

    movepipes(pipes, pipe_speed, dt)
    genpipes(pipes)
    drawpipes(pipes)

    keys = pygame.key.get_pressed()

    if keys[pygame.K_ESCAPE]:
        running = False

    moveplayer(player, dt, scale)

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()
