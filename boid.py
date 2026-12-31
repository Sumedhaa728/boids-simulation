import pygame
import random
import math

class Boid:
    def __init__(self, x, y):
        self.position = pygame.Vector2(x, y)

        vx = random.uniform(-2, 2)     # random x-coordinate of velocity vector unique to each boid
        vy = random.uniform(-2, 2)     # random y-coordinate of velocity vector unique to each boid
        self.velocity = pygame.Vector2(vx, vy)
        self.acceleration = pygame.Vector2(0, 0)

        # Limits so boids move smoothly and don't rocket off the screen
        self.max_speed = 4
        self.max_force = 0.1  # How sharply a boid can turn
        self.wing_phase = random.uniform(0, 6.28)  # Random starting point in the flap cycle

    # x------------------------------------------------------------------x
    def align(self, flock):
        perception_radius = 60  # How far this boid can "see"
        steering = pygame.Vector2(0, 0)
        total = 0

        for other in flock:
            distance = self.position.distance_to(other.position)
            if other != self and distance < perception_radius:
                steering += other.velocity
                total += 1

        if total > 0:
            steering /= total  # Average velocity of neighbors
            if steering.length() > 0:
                steering.scale_to_length(self.max_speed)
            steering -= self.velocity  # Desired minus current = steering nudge
            if steering.length() > self.max_force:
                steering.scale_to_length(self.max_force)

        return steering
    # x-----------------------------------------------------------------------------x
    def cohesion(self, flock):
        perception_radius = 60
        steering = pygame.Vector2(0, 0)
        total = 0

        for other in flock:
            distance = self.position.distance_to(other.position)
            if other != self and distance < perception_radius:
                steering += other.position  # <-- position instead of velocity!
                total += 1

        if total > 0:
            steering /= total            # Average position (center of the group)
            steering -= self.position    # Arrow from ME pointing TO the center
            if steering.length() > 0:
                steering.scale_to_length(self.max_speed)
            steering -= self.velocity    # Desired minus current = steering nudge
            if steering.length() > self.max_force:
                steering.scale_to_length(self.max_force)

        return steering
    # x-------------------------------------------------------------------------------x
    def separation(self, flock):
        perception_radius = 35  # Smaller "personal space" bubble
        steering = pygame.Vector2(0, 0)
        total = 0

        for other in flock:
            distance = self.position.distance_to(other.position)
            if other != self and 0 < distance < perception_radius:
                diff = self.position - other.position  # Arrow pointing AWAY from neighbor
                diff /= (distance * distance)          # Stronger push when closer
                steering += diff
                total += 1

        if total > 0:
            steering /= total
            if steering.length() > 0:
                steering.scale_to_length(self.max_speed)
            steering -= self.velocity
            if steering.length() > self.max_force:
                steering.scale_to_length(self.max_force)

        return steering
    # x----------------------------------------------------------------------------x

    def flee(self, target_pos):
        flee_radius = 100
        steering = pygame.Vector2(0, 0)
        distance = self.position.distance_to(target_pos)

        if 0 < distance < flee_radius:
            diff = self.position - target_pos  # Point AWAY from the cursor
            diff.scale_to_length(self.max_speed)
            steering = diff - self.velocity
            if steering.length() > self.max_force * 3:
                # Allow a sharper turn than normal flocking so they react quickly
                steering.scale_to_length(self.max_force * 3)

        return steering


    # x--------------------------------------------------------------------------x

    def apply_behaviors(self, flock, mouse_pos=None):
        alignment = self.align(flock)
        cohesion = self.cohesion(flock)
        separation = self.separation(flock)

        self.acceleration += alignment
        self.acceleration += cohesion
        self.acceleration += separation * 1.5

        if mouse_pos is not None:
            flee_force = self.flee(mouse_pos)
            self.acceleration += flee_force * 2.0

    # x----------------------------------------------------------------------------x
    def update(self, width, height):
        # Update velocity and keep it under max_speed
        self.velocity += self.acceleration
        if self.velocity.length() > self.max_speed:
            self.velocity.scale_to_length(self.max_speed)

        # Move forward and reset acceleration for the next frame
        self.position += self.velocity
        self.acceleration *= 0

        # Screen wrapping
        if self.position.x > width:
            self.position.x = 0
        elif self.position.x < 0:
            self.position.x = width

        if self.position.y > height:
            self.position.y = 0
        elif self.position.y < 0:
            self.position.y = height

    # x---------------------------------------------------------------------------------x
    def draw(self, screen):
        if self.velocity.length() > 0:
            direction = self.velocity.normalize()
        else:
            direction = pygame.Vector2(1, 0)

        # Advance the flap cycle slightly each frame
        self.wing_phase += 0.25
        # Oscillates smoothly between -15 and +15 degrees
        wing_flap = math.sin(self.wing_phase) * 15

        tip = self.position + direction * 11
        left_wing = self.position + direction.rotate(120 + wing_flap) * 8
        tail = self.position - direction * 3  # Indented tail notch
        right_wing = self.position + direction.rotate(-120 - wing_flap) * 8

        pygame.draw.polygon(screen, (56, 189, 248), [tip, left_wing, tail, right_wing])


