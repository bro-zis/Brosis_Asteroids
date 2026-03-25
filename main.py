import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT   
from logger import log_state   
from player import Player
from circleshape import CircleShape

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()    # making clock object
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    loop = 5
    while loop > 0:     #game loop refreshing frames and searching user inputs infinantly
        log_state()
        #for event in pygame.event.get():
        #    pass
        screen.fill('black')  #setting game screen to black
        player.update(dt)
        player.draw(screen)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(60)/1000 #will pause the game loop until 1/60th of a second has passed


if __name__ == "__main__":
    main()
