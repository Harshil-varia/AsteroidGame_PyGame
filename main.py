import pygame 
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import CircleShape
from shot import Shot
import sys


def main():
  pygame.init()
  screen = pygame.display.set_mode(((SCREEN_WIDTH,SCREEN_HEIGHT)))
  clock = pygame.time.Clock()

  updatable = pygame.sprite.Group()
  drawable = pygame.sprite.Group()
  asteriods = pygame.sprite.Group()
  shots = pygame.sprite.Group()
  
  Player.containers = (updatable, drawable)
  Asteroid.containers = (asteriods, updatable, drawable)  
  AsteroidField.containers = (updatable)
  Shot.containers = (shots, drawable, updatable)
  
  asteriod_field = AsteroidField()
  
  player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
  
  dt = 0
  
  while(True):
    log_state()
    
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        return
    
    updatable.update(dt)
    
    for as_s in asteriods:
      if(CircleShape.collides_with(as_s, player)):
        log_event("player_hit")
        print("Game Over!")
        sys.exit()
    
    for as_s in asteriods:
      for shott in shots:
        if(CircleShape.collides_with(as_s, shott)):
          log_event("asteroid_shot")
          as_s.split()
          shott.kill()
    
    screen.fill("black")
    
    for thing in drawable:
      thing.draw(screen)
      
    pygame.display.flip()  
    
    dt=clock.tick(60) / 1000
    
   

if __name__ == "__main__":
    main()
