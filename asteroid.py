import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.position += self.velocity * dt
        if keys[pygame.K_s]:
            self.position += self.velocity * -dt
        if keys[pygame.K_a]:
            self.position += self.velocity * -dt
        if keys[pygame.K_d]:
            self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            first_vector = self.velocity.rotate(angle)
            second_vector = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            ast1 = Asteroid(self.position[0], self.position[1], new_radius)
            ast2 = Asteroid(self.position[0], self.position[1], new_radius)
            ast1.velocity = first_vector * 1.2
            ast2.velocity = second_vector * 1.2
