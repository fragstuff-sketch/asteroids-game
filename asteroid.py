import pygame
import random
from constants import LINE_WIDTH
from circleshape import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, ("white"), self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return
        log_event("asteroid_split")
        random_angle = random.uniform(20,50)
        asteroid_1_new_vector = self.velocity.rotate(random_angle)
        asteroid_2_new_vector = self.velocity.rotate(-random_angle)
        self.radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_1 = Asteroid(self.position.x, self.position.y, self.radius)
        asteroid_2 = Asteroid(self.position.x, self.position.y, self.radius)
        asteroid_1.velocity = asteroid_1_new_vector * 1.2
        asteroid_2.velocity = asteroid_2_new_vector * 1.2
        self.kill()
