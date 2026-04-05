import pygame
from circleshape import CircleShape
import constants as c
import random
from logger import log_event

class Asteroid(CircleShape):
    
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)
        
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,c.LINE_WIDTH)
    
    def update(self,dt):
        self.position += self.velocity * dt 
    
    def split(self):
        self.kill()
        if self.radius <= c.ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        new_direction1 = self.velocity.rotate(angle)
        new_direction2 = self.velocity.rotate(-angle)
        new_radius = self.radius - c.ASTEROID_MIN_RADIUS
        
        astroid1 = Asteroid(self.position.x,self.position.y,new_radius)
        astroid2 = Asteroid(self.position.x,self.position.y,new_radius)
        
        astroid1.velocity = new_direction1*1.2
        astroid2.velocity = new_direction2*1.2
