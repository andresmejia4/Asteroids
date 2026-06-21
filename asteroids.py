import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        
    def draw(self, surface) -> None:
        pygame.draw.circle(surface, "white", self.position, self.radius, width=LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position +=  (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        
        asteroid1 = self.velocity.rotate(random.uniform(20, 50))
        asteroid2 = self.velocity.rotate(random.uniform(-20, -50))
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        Asteroid(self.position.x, self.position.y, new_radius).velocity = self.velocity.rotate(random.uniform(20, 50)) * 1.2
        Asteroid(self.position.x, self.position.y, new_radius).velocity = self.velocity.rotate(random.uniform(-20, -50)) * 1.2