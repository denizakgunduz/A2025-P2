import pygame
import math
from game_object import GameObject
from constants import *

class Pacman(GameObject):
    """Pacman player class"""
    
    def __init__(self, x, y):
        super().__init__(x, y, CELL_WIDTH//1.8, CELL_HEIGHT//1.8, YELLOW)
        self.start_x = x
        self.start_y = y
        self.direction = 0  # 0=right, 1=down, 2=left, 3=up
        self.next_direction = 0
        self.speed = PACMAN_SPEED
        self.mouth_open = True
        self.mouth_timer = 0
        self.x = x - self.width // 2
        self.y = y - self.height // 2

    def handle_input(self, key):
        """Handle keyboard input for movement"""
        # TODO: Écrire votre code ici
        if key == pygame.K_RIGHT :
            self.next_direction = 0
        elif key == pygame.K_DOWN :
            self.next_direction = 1
        elif key == pygame.K_LEFT :
            self.next_direction = 2
        elif key == pygame.K_UP :
            self.next_direction = 3


    def update(self, maze):
        """Update Pacman's position and state"""
        # Update mouth animation
        self.mouth_timer += 1
        if self.mouth_timer >= 10:
            self.mouth_open = not self.mouth_open
            self.mouth_timer = 0
        
        # Get next position based on next_direction
        new_x, new_y, hitbox = self.get_next_position(self.next_direction)

        # Check if there is collision with a wall
        if not maze.is_wall_collision(hitbox):
            self.direction = self.next_direction
            self.x = new_x
            self.y = new_y
        else :
            new_x, new_y, hitbox = self.get_next_position()
            if not maze.is_wall_collision(hitbox) :
                self.x = new_x
                self.y = new_y


    def get_next_position(self, direction = None):

        new_x, new_y = self.x , self.y
        #if direction is None :
            #direction = self.direction
    
        """
        Get the next position based on direction

        The hitbox will be used to detect collisions before moving.
        Returns new_x, new_y, hitbox
        """
        #new_x , new_y = self.x , self.y
        #hitbox = None

        # TODO: Écrire votre code ici
        if direction == 0 :
            new_x += self.speed
        elif direction == 1 :
            new_y += self.speed
        elif direction == 2 :
            new_x -= self.speed
        elif direction == 3 :
            new_y -= self.speed

        hitbox = pygame.Rect(new_x , new_y , self.width , self.height)

        
        return new_x, new_y, hitbox
    
    def draw(self, screen):
        """Draw Pacman with mouth animation"""
        center_x = int(self.x + self.width // 2)
        center_y = int(self.y + self.height // 2)
        radius = int(self.width // 2)
        eye_x = 0
        eye_y = 0

        # TODO: Écrire votre code ici
        # Draw Pacman body
        if self.mouth_open :
            #pygame.draw.circle(screen, YELLOW, (center_x, center_y), radius)
            points = []
            if self.direction == 0 : #droite
                start_angle, end_angle = 30, 330
                eye_x = center_x + radius // 4
                eye_y = center_y - radius // 2
            elif self.direction == 3 : #down
                start_angle, end_angle = -30, 210
                eye_x = center_x + radius // 2
                eye_y = center_y - radius // 4
            elif self.direction == 2 : #gauche
                start_angle, end_angle = -150, 150
                eye_x = center_x + radius // 4
                eye_y = center_y - radius // 2
            elif self.direction == 1 : #up
                start_angle, end_angle = -240, 60
                eye_x = center_x + radius // 2
                eye_y = center_y - radius // 4

            #points = [(center_x, center_y)]

            for angle in range(start_angle, end_angle  + 5,5) :
                rad = math.radians(angle)
                px = center_x + radius * math.cos(rad)
                py = center_y + radius * math.sin(rad)
                p_add = (px,py)
                points.append(p_add)
            
            points.append((center_x, center_y))

            pygame.draw.polygon(screen, YELLOW, points)

        else :
            pygame.draw.circle(screen, YELLOW, (center_x, center_y), radius)
            eye_x, eye_y = center_x + radius // 4, center_y - radius // 2
        
        print('test pacman')

        # Draw Pacman eye
        pygame.draw.circle(screen, BLACK, (eye_x , eye_y), radius // 6)
    
    def reset_position(self):
        """Reset Pacman to starting position"""
        self.x = self.start_x - self.width // 2
        self.y = self.start_y - self.height // 2
        self.direction = 0
        self.next_direction = 0