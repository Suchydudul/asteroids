import circleshape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from logger import log_event
import random

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "White", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity *dt

    def split(self, asteroid):
        asteroid.kill()
        if asteroid.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random_angle = random.uniform(20,50)
        asteroid_split_1_vector = self.velocity.rotate(random_angle)
        asteroid_split_2_vector = self.velocity.rotate(-random_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_split_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_split_2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_split_1.velocity = asteroid_split_1_vector * 1.2
        asteroid_split_2.velocity = asteroid_split_2_vector * 1.2