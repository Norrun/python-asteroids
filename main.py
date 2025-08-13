import pygame 
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *
def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    # Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteorids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    #player
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    # Asteroids 
    Asteroid.containers = (asteorids, updatable, drawable)
    AsteroidField.containers = (updatable)
    field = AsteroidField()
    # Shots
    Shot.containers = (shots, updatable, drawable)
    while True:
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # MAIN
        # input handeling/updating
        updatable.update(dt)

        # Collisions
        for asteroid in asteorids:
            if asteroid.colliding(player):
                print("Game over!")
                return
            for shot in shots:
                if asteroid.colliding(shot):
                    asteroid.split()
                    shot.kill()
        
        
        # rendering
        screen.fill((0,0,0))
        for d in drawable:
            d.draw(screen)
        

        # FOOT
        pygame.display.flip()
        dt = clock.tick(60) / 1000
if __name__ == "__main__":
    main()
