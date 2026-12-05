import random

from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_state, log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        
    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        
    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)
        
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return "this was a small asteroid and we're done"
        log_event("asteroid_split")
        new_angle = random.uniform(20, 50)
        sub_asteroid_rotation_one =self.velocity.rotate(new_angle)
        sub_asteroid_rotation_two =self.velocity.rotate(-abs(new_angle))
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        sub_asteroid_one = Asteroid(self.position[0], self.position[1], new_radius)
        sub_asteroid_two = Asteroid(self.position[0], self.position[1], new_radius)
        sub_asteroid_one.velocity = sub_asteroid_rotation_one * 1.2
        sub_asteroid_two.velocity = sub_asteroid_rotation_two * 1.2