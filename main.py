# this allows us to use code from the open-source pygame library throughout this file
import sys
import pygame
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    AsteroidField()

    while(1):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return        
        log_state()
        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)

        dt = clock.tick(60)/1000
        updatable.update(dt)
        
        for asteroid in asteroids:
            for shot in shots:
                if(shot.collides_with(asteroid)):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

            if(player.collides_with(asteroid)):
                log_event("player_hit")
                print("Game over!")
                sys.exit()            

        pygame.display.flip()

if __name__ == "__main__":
    main()
