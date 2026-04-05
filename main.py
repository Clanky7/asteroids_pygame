import sys
import pygame
from constants import * 
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
import asteroidfield as afield
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    afield.AsteroidField.containers = (updatable)
    Asteroid.containers = (updatable,drawable,asteroids)
    Player.containers = (updatable,drawable)
    Shot.containers = (updatable,drawable,shots)
    
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    astero_field = afield.AsteroidField()
    while True:
        log_state()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        
        for astroid in asteroids:
            if astroid.collides_with(player):
                log_event("player_hit")
                print("game over")
                sys.exit()
        for astroid in asteroids:
            for shot in shots:
                if astroid.collides_with(shot):
                    log_event("asteroid_shot")
                    astroid.split()
                    shot.kill()
                    
        screen.fill("black") 
        for item in drawable:
            item.draw(screen)    
        pygame.display.flip()
        
        dt = clock.tick(60)/1000
        
                
        
if __name__ == "__main__":
    main()
