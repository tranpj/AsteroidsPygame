import pygame
import random
from circleshape import *
from constants import ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", center=self.position, radius=self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if(self.radius < ASTEROID_MIN_RADIUS):
            return
        else:
            log_event("asteroid_split")

            randomAngle = random.uniform(20.0, 50.0)
            first_vector = self.velocity.rotate(randomAngle)
            second_vector = self.velocity.rotate(-randomAngle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            first_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            second_asteroid = Asteroid(self.position.x, self.position.y, new_radius)

            first_asteroid.velocity = first_vector * 1.2
            second_asteroid.velocity = second_vector * 1.2