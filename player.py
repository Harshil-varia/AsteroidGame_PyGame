import pygame
from circleshape import CircleShape
from constants import *
from shot import Shot


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def rotate(self, dt):
        self.rotation = dt * PLAYER_TURN_SPEED * 110
    
    def update(self, dt):
        keys = pygame.key.get_pressed()
        
        self.cooldown -= dt
        if keys[pygame.K_a]:
           self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            if self.cooldown > 0:
                pass
            else:
                self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
                self.shoot()
        

            
    def move(self, dt):
        unit_vector = pygame.Vector2(0,1)
        rotate_vector = unit_vector.rotate(self.rotation)
        rotate_with_speed_vector = rotate_vector * PLAYER_SPEED * dt
        self.position += rotate_with_speed_vector
        
    def shoot(self):
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        unit_vector = pygame.Vector2(0,1)
        rotate_vector = unit_vector.rotate(self.rotation)
        rotate_with_speed = rotate_vector * PLAYER_SHOOT_SPEED 
        shot.velocity += rotate_with_speed
        