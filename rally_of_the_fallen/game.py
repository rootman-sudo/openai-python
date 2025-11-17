"""
Rally of the Fallen - 3D Racing Prototype
A high-octane action-racing game with disasters and chaos
"""

import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math
import random
import time

# Game Constants
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
RACE_DURATION = 60  # 1 minute race
TRACK_LENGTH = 200
TRACK_WIDTH = 15

# Colors
COLOR_SKY = (0.4, 0.6, 0.9, 1.0)
COLOR_TRACK = (0.3, 0.3, 0.35, 1.0)
COLOR_WATER = (0.1, 0.3, 0.6, 0.7)
COLOR_PLAYER = (0.9, 0.2, 0.2, 1.0)
COLOR_AI = (0.2, 0.2, 0.9, 1.0)
COLOR_WAVE = (0.0, 0.4, 0.8, 0.6)

class Vector3:
    def __init__(self, x=0, y=0, z=0):
        self.x = x
        self.y = y
        self.z = z
    
    def __add__(self, other):
        return Vector3(self.x + other.x, self.y + other.y, self.z + other.z)
    
    def __sub__(self, other):
        return Vector3(self.x - other.x, self.y - other.y, self.z - other.z)
    
    def __mul__(self, scalar):
        return Vector3(self.x * scalar, self.y * scalar, self.z * scalar)
    
    def length(self):
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)
    
    def normalize(self):
        length = self.length()
        if length > 0:
            return Vector3(self.x / length, self.y / length, self.z / length)
        return Vector3(0, 0, 0)

class Car:
    def __init__(self, position, color, is_player=False):
        self.position = position
        self.velocity = Vector3(0, 0, 0)
        self.rotation = 0
        self.color = color
        self.is_player = is_player
        self.hp = 100
        self.max_hp = 100
        self.speed = 0
        self.max_speed = 50 if is_player else 45
        self.acceleration = 0.5
        self.brake_power = 1.0
        self.turn_speed = 2.5
        self.width = 2.0
        self.length = 3.5
        self.height = 1.5
        self.is_hero = False
        self.hero_mode_active = False
        self.hero_altitude = 0
        self.finished = False
        self.finish_time = None
        
    def update(self, dt, keys=None, track_bounds=None):
        if self.hero_mode_active:
            # Hero jetpack mode
            self.hero_altitude += dt * 5
            if self.hero_altitude > 20:
                self.hero_altitude = 20
            self.position.y = self.hero_altitude
            return
        
        if self.is_player and keys:
            # Player controls
            if keys[K_UP] or keys[K_w]:
                self.speed = min(self.speed + self.acceleration, self.max_speed)
            elif keys[K_DOWN] or keys[K_s]:
                self.speed = max(self.speed - self.brake_power, -self.max_speed * 0.5)
            else:
                # Natural deceleration
                if self.speed > 0:
                    self.speed = max(0, self.speed - 0.2)
                elif self.speed < 0:
                    self.speed = min(0, self.speed + 0.2)
            
            if keys[K_LEFT] or keys[K_a]:
                self.rotation += self.turn_speed * dt * 60
            if keys[K_RIGHT] or keys[K_d]:
                self.rotation -= self.turn_speed * dt * 60
        else:
            # AI behavior
            if not self.finished:
                self.speed = self.max_speed * (0.8 + random.random() * 0.2)
                # Simple AI steering to stay on track
                if abs(self.position.x) > TRACK_WIDTH / 2 - 2:
                    if self.position.x > 0:
                        self.rotation += 1.5 * dt * 60
                    else:
                        self.rotation -= 1.5 * dt * 60
        
        # Update position based on speed and rotation
        rad = math.radians(self.rotation)
        self.velocity.x = -math.sin(rad) * self.speed
        self.velocity.z = -math.cos(rad) * self.speed
        
        self.position = self.position + self.velocity * dt
        
        # Keep on track
        if track_bounds:
            self.position.x = max(-TRACK_WIDTH/2 + 1, min(TRACK_WIDTH/2 - 1, self.position.x))
        
        # Check finish line
        if self.position.z < -TRACK_LENGTH and not self.finished:
            self.finished = True
            self.finish_time = time.time()
    
    def draw(self):
        glPushMatrix()
        glTranslatef(self.position.x, self.position.y, self.position.z)
        glRotatef(self.rotation, 0, 1, 0)
        
        # Draw car body
        glColor4f(*self.color)
        
        # Main body
        glBegin(GL_QUADS)
        # Front
        glVertex3f(-self.width/2, 0, -self.length/2)
        glVertex3f(self.width/2, 0, -self.length/2)
        glVertex3f(self.width/2, self.height, -self.length/2)
        glVertex3f(-self.width/2, self.height, -self.length/2)
        # Back
        glVertex3f(-self.width/2, 0, self.length/2)
        glVertex3f(self.width/2, 0, self.length/2)
        glVertex3f(self.width/2, self.height, self.length/2)
        glVertex3f(-self.width/2, self.height, self.length/2)
        # Left
        glVertex3f(-self.width/2, 0, -self.length/2)
        glVertex3f(-self.width/2, self.height, -self.length/2)
        glVertex3f(-self.width/2, self.height, self.length/2)
        glVertex3f(-self.width/2, 0, self.length/2)
        # Right
        glVertex3f(self.width/2, 0, -self.length/2)
        glVertex3f(self.width/2, self.height, -self.length/2)
        glVertex3f(self.width/2, self.height, self.length/2)
        glVertex3f(self.width/2, 0, self.length/2)
        # Top
        glVertex3f(-self.width/2, self.height, -self.length/2)
        glVertex3f(self.width/2, self.height, -self.length/2)
        glVertex3f(self.width/2, self.height, self.length/2)
        glVertex3f(-self.width/2, self.height, self.length/2)
        glEnd()
        
        # Draw wheels
        glColor3f(0.1, 0.1, 0.1)
        wheel_positions = [
            (-self.width/2 - 0.3, -0.3, -self.length/3),
            (self.width/2 + 0.3, -0.3, -self.length/3),
            (-self.width/2 - 0.3, -0.3, self.length/3),
            (self.width/2 + 0.3, -0.3, self.length/3),
        ]
        for wx, wy, wz in wheel_positions:
            glPushMatrix()
            glTranslatef(wx, wy, wz)
            self._draw_cube(0.4, 0.6, 0.4)
            glPopMatrix()
        
        glPopMatrix()
        
        # Draw hero indicator if in hero mode
        if self.is_hero and not self.hero_mode_active:
            glPushMatrix()
            glTranslatef(self.position.x, self.position.y + 3, self.position.z)
            glColor4f(1.0, 1.0, 0.0, 0.8)
            self._draw_cube(0.5, 0.5, 0.5)
            glPopMatrix()
    
    def _draw_cube(self, w, h, d):
        glBegin(GL_QUADS)
        # Simple cube
        glVertex3f(-w/2, -h/2, -d/2)
        glVertex3f(w/2, -h/2, -d/2)
        glVertex3f(w/2, h/2, -d/2)
        glVertex3f(-w/2, h/2, -d/2)
        glEnd()

class Disaster:
    def __init__(self, disaster_type="tsunami"):
        self.type = disaster_type
        self.active = False
        self.start_time = None
        self.wave_position = TRACK_LENGTH + 50
        self.wave_height = 0
        self.wave_speed = 15
        self.hero_selected = False
        self.hero_minigame_active = False
        self.hero_success = False
        self.minigame_progress = 0
        self.minigame_target = 100
        
    def activate(self, current_time):
        self.active = True
        self.start_time = current_time
        self.wave_height = 5
        
    def update(self, dt, cars):
        if not self.active:
            return
        
        # Move wave forward
        self.wave_position -= self.wave_speed * dt
        
        # Select hero (last place car)
        if not self.hero_selected and self.wave_position < TRACK_LENGTH * 0.7:
            last_car = max(cars, key=lambda c: c.position.z)
            last_car.is_hero = True
            self.hero_selected = True
            self.hero_minigame_active = True
        
        # Hero minigame auto-progress (simplified)
        if self.hero_minigame_active:
            self.minigame_progress += dt * 30
            if self.minigame_progress >= self.minigame_target:
                self.hero_success = True
                self.hero_minigame_active = False
                # Activate hero jetpack mode
                for car in cars:
                    if car.is_hero:
                        car.hero_mode_active = True
        
        # Affect cars
        for car in cars:
            if car.position.z > self.wave_position - 10 and not car.hero_mode_active:
                # Wave is catching up
                car.speed *= 0.95  # Slow down effect
    
    def draw(self):
        if not self.active:
            return
        
        # Draw tsunami wave
        glPushMatrix()
        glTranslatef(0, 0, self.wave_position)
        glColor4f(*COLOR_WAVE)
        
        # Wave wall
        glBegin(GL_QUADS)
        for i in range(-3, 4):
            x_offset = i * 5
            wave_offset = math.sin(time.time() * 2 + i) * 2
            glVertex3f(x_offset - 2.5, 0, wave_offset)
            glVertex3f(x_offset + 2.5, 0, wave_offset)
            glVertex3f(x_offset + 2.5, self.wave_height, wave_offset)
            glVertex3f(x_offset - 2.5, self.wave_height, wave_offset)
        glEnd()
        
        glPopMatrix()

class Track:
    def __init__(self):
        self.length = TRACK_LENGTH
        self.width = TRACK_WIDTH
        
    def draw(self):
        # Draw track surface
        glColor4f(*COLOR_TRACK)
        glBegin(GL_QUADS)
        glVertex3f(-self.width/2, -0.1, self.length)
        glVertex3f(self.width/2, -0.1, self.length)
        glVertex3f(self.width/2, -0.1, -self.length)
        glVertex3f(-self.width/2, -0.1, -self.length)
        glEnd()
        
        # Draw track lines
        glColor3f(1.0, 1.0, 1.0)
        glLineWidth(2)
        glBegin(GL_LINES)
        for z in range(-int(self.length), int(self.length), 10):
            glVertex3f(0, 0, z)
            glVertex3f(0, 0, z + 5)
        glEnd()
        
        # Draw track borders
        glColor3f(0.8, 0.1, 0.1)
        glLineWidth(3)
        glBegin(GL_LINES)
        glVertex3f(-self.width/2, 0, self.length)
        glVertex3f(-self.width/2, 0, -self.length)
        glVertex3f(self.width/2, 0, self.length)
        glVertex3f(self.width/2, 0, -self.length)
        glEnd()
        
        # Draw finish line
        glColor3f(1.0, 1.0, 1.0)
        glLineWidth(5)
        glBegin(GL_LINES)
        glVertex3f(-self.width/2, 0, -self.length)
        glVertex3f(self.width/2, 0, -self.length)
        glEnd()
        
        # Draw start line
        glBegin(GL_LINES)
        glVertex3f(-self.width/2, 0, self.length - 10)
        glVertex3f(self.width/2, 0, self.length - 10)
        glEnd()

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), DOUBLEBUF | OPENGL)
        pygame.display.set_caption("Rally of the Fallen - Prototype")
        
        # Setup OpenGL
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glMatrixMode(GL_PROJECTION)
        gluPerspective(45, (SCREEN_WIDTH / SCREEN_HEIGHT), 0.1, 500.0)
        glMatrixMode(GL_MODELVIEW)
        
        # Game objects
        self.track = Track()
        self.player = Car(Vector3(0, 0, TRACK_LENGTH - 20), COLOR_PLAYER, is_player=True)
        self.ai_car = Car(Vector3(3, 0, TRACK_LENGTH - 15), COLOR_AI, is_player=False)
        self.cars = [self.player, self.ai_car]
        self.disaster = Disaster("tsunami")
        
        # Game state
        self.running = True
        self.clock = pygame.time.Clock()
        self.start_time = time.time()
        self.game_phase = "racing"  # racing, disaster, invasion, finished
        self.disaster_triggered = False
        
        # Camera
        self.camera_distance = 15
        self.camera_height = 8
        self.camera_angle = 30
        
        # Font for UI
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == QUIT:
                self.running = False
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    self.running = False
    
    def update(self):
        dt = self.clock.tick(60) / 1000.0
        keys = pygame.key.get_pressed()
        
        # Update cars
        for car in self.cars:
            car.update(dt, keys if car.is_player else None, track_bounds=True)
        
        # Game phase management
        elapsed_time = time.time() - self.start_time
        
        # Trigger disaster at 20 seconds
        if elapsed_time > 20 and not self.disaster_triggered:
            self.disaster.activate(time.time())
            self.disaster_triggered = True
            self.game_phase = "disaster"
        
        # Update disaster
        if self.disaster_triggered:
            self.disaster.update(dt, self.cars)
        
        # Check if race is finished
        if elapsed_time > RACE_DURATION or all(car.finished for car in self.cars):
            self.game_phase = "finished"
    
    def draw(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        
        # Set camera to follow player
        cam_x = self.player.position.x
        cam_y = self.player.position.y + self.camera_height
        cam_z = self.player.position.z + self.camera_distance
        
        gluLookAt(
            cam_x, cam_y, cam_z,  # Camera position
            self.player.position.x, self.player.position.y, self.player.position.z - 5,  # Look at
            0, 1, 0  # Up vector
        )
        
        # Draw sky color
        glClearColor(*COLOR_SKY)
        
        # Draw game objects
        self.track.draw()
        self.disaster.draw()
        
        for car in self.cars:
            car.draw()
        
        # Draw 2D UI overlay
        self.draw_ui()
        
        pygame.display.flip()
    
    def draw_ui(self):
        # Switch to 2D rendering for UI
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        glOrtho(0, SCREEN_WIDTH, SCREEN_HEIGHT, 0, -1, 1)
        glMatrixMode(GL_MODELVIEW)
        glPushMatrix()
        glLoadIdentity()
        
        glDisable(GL_DEPTH_TEST)
        
        # Calculate race info
        elapsed_time = time.time() - self.start_time
        remaining_time = max(0, RACE_DURATION - elapsed_time)
        
        # Time display
        time_text = f"Time: {int(remaining_time)}s"
        self.render_text(time_text, 20, 20, (255, 255, 255))
        
        # Speed display
        speed_text = f"Speed: {int(self.player.speed * 2)} km/h"
        self.render_text(speed_text, 20, 60, (255, 255, 255))
        
        # Phase display
        phase_text = f"Phase: {self.game_phase.upper()}"
        phase_color = (255, 255, 0) if self.game_phase == "disaster" else (255, 255, 255)
        self.render_text(phase_text, 20, 100, phase_color)
        
        # Hero status
        if self.player.is_hero:
            hero_text = "YOU ARE THE HERO!"
            self.render_text(hero_text, SCREEN_WIDTH // 2 - 150, 150, (255, 215, 0))
            
            if self.disaster.hero_minigame_active:
                progress_text = f"Minigame: {int(self.disaster.minigame_progress)}%"
                self.render_text(progress_text, SCREEN_WIDTH // 2 - 100, 200, (255, 255, 255))
        
        # Jetpack mode
        if self.player.hero_mode_active:
            jetpack_text = "JETPACK MODE ACTIVE!"
            self.render_text(jetpack_text, SCREEN_WIDTH // 2 - 150, 250, (0, 255, 255))
        
        # Controls
        controls_text = "Controls: WASD/Arrows to move | ESC to quit"
        self.render_text(controls_text, 20, SCREEN_HEIGHT - 40, (200, 200, 200), self.small_font)
        
        # Disaster warning
        if self.disaster.active and not self.disaster.hero_selected:
            warning_text = "TSUNAMI APPROACHING!"
            self.render_text(warning_text, SCREEN_WIDTH // 2 - 150, 100, (255, 0, 0))
        
        # Finish status
        if self.game_phase == "finished":
            finish_text = "RACE COMPLETE!"
            self.render_text(finish_text, SCREEN_WIDTH // 2 - 120, SCREEN_HEIGHT // 2, (0, 255, 0))
        
        glEnable(GL_DEPTH_TEST)
        
        glMatrixMode(GL_PROJECTION)
        glPopMatrix()
        glMatrixMode(GL_MODELVIEW)
        glPopMatrix()
    
    def render_text(self, text, x, y, color, font=None):
        if font is None:
            font = self.font
        text_surface = font.render(text, True, color)
        text_data = pygame.image.tostring(text_surface, "RGBA", True)
        
        glRasterPos2f(x, y)
        glDrawPixels(text_surface.get_width(), text_surface.get_height(),
                     GL_RGBA, GL_UNSIGNED_BYTE, text_data)
    
    def run(self):
        print("=" * 60)
        print("RALLY OF THE FALLEN - Prototype")
        print("=" * 60)
        print("\nControls:")
        print("  W/UP    - Accelerate")
        print("  S/DOWN  - Brake/Reverse")
        print("  A/LEFT  - Turn Left")
        print("  D/RIGHT - Turn Right")
        print("  ESC     - Quit")
        print("\nGame Flow:")
        print("  1. Race for 20 seconds")
        print("  2. Tsunami disaster hits!")
        print("  3. Last place becomes THE HERO")
        print("  4. Hero completes minigame and gets JETPACK MODE")
        print("  5. Race to the finish!")
        print("\n" + "=" * 60)
        print("Starting game...\n")
        
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
        
        pygame.quit()
        print("\nThanks for playing Rally of the Fallen!")

def main():
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
