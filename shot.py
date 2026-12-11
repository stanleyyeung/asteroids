import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS, LINE_WIDTH

class Shot(CircleShape):

    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        #keys = pygame.key.get_pressed()

        #if keys[pygame.K_w]:
        #    self.position += self.velocity * dt
        #if keys[pygame.K_s]:
        #    self.position += self.velocity * -dt
        #if keys[pygame.K_a]:
        #    self.position += self.velocity * -dt
        #if keys[pygame.K_d]:
        self.position += self.velocity * dt
