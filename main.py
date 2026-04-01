import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT   
from logger import log_state   
from player import Player
from circleshape import CircleShape
from asteroidfield import AsteroidField
from asteroid import Asteroid
from logger import log_event
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()    # making clock object
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    shots = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Shot.containers = (updatable, drawable, shots)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroidfield = AsteroidField()
   

    loop = 5
    while loop > 0:     #game loop refreshing frames and searching user inputs infinantly
        log_state()
        #for event in pygame.event.get():
        #    pass
                # Update everything
        for obj in updatable:
            obj.update(dt)

        #player.update(dt)
        #player.draw(screen)    VVVVAdded Groups to useVVVVVVVV

        #Draw everything
        screen.fill('black')  #setting game screen to black
        for obj in drawable:
            obj.draw(screen)
        
        pygame.display.flip()

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print ('Game Over!')
                sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(60)/1000 #will pause the game loop until 1/60th of a second has passed


if __name__ == "__main__":
    main()
