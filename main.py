import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroids import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    # Iniciando el programa
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) # Configura el tamaño de la ventana
    
    clock = pygame.time.Clock()
    dt = 0.0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    asteroidsfield = pygame.sprite.Group()
    AsteroidField.containers = (asteroidsfield, updatable)
    
    AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2) # Crea un jugador en el centro de la pantalla


    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        #------Acá el orden de estas 3 lineas es importante, no las cambies------
        screen.fill("black") # Limpia la pantalla con un color de fondo
        
        updatable.update(dt) # Actualiza el estado de cada sprite en el grupo updatable
        
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        for sprite in drawable:
            sprite.draw(screen) # Dibuja cada sprite en el grupo drawable


        pygame.display.flip() # Actualiza la pantalla
        #------------------------------------------------------------------------

        dt = clock.tick(60) / 1000 # Limita a 60 FPS y convierte a segundos

        

        

if __name__ == "__main__":
    main()
