import pygame
import sys
import random

WINDOW_SIZE = (800, 600)
WINDOW_CAPTION = "Gravitational Attraction"
FPS = 60

VECTOR_SCALE = 1
INITIAL_VELOCITY_SCALE = 0

G = 0.00001

NUMBER_OF_BODIES = 10

class Body:
    def __init__(self, x, y, mass, radius, color, velocity):
        self.x = x
        self.y = y
        self.mass = mass
        self.radius = radius
        self.color = color
        self.velocity = velocity


class Simulation:
    def __init__(self):
        # self.bodies = [
        #     Body(50, WINDOW_SIZE[1] / 2 - 50, 1, 10, (0, 0, 140), (10, 0)),
        #     Body(WINDOW_SIZE[0] / 2, WINDOW_SIZE[1] / 2, 100000000, 10, (255, 0, 0), (0, 0)),
        # ]
        self.bodies = []
        for i in range(NUMBER_OF_BODIES):
            x = random.uniform(0, WINDOW_SIZE[0])
            y = random.uniform(0, WINDOW_SIZE[1])
            mass = random.uniform(100, 100000)
            radius = 10 #mass * 0.001
            velocity = (random.uniform(-10, 10) * INITIAL_VELOCITY_SCALE, random.uniform(-10, 10) * INITIAL_VELOCITY_SCALE)
            self.bodies.append(Body(x, y, mass, radius, (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)), velocity))

    def draw(self, screen, dt):
        screen.fill((0, 0, 0))
        for body in self.bodies:
            # Reflect from screen edges
            if body.x - body.radius < 0:
                body.x = body.radius
                body.velocity = (-body.velocity[0], body.velocity[1])
            elif body.x + body.radius > WINDOW_SIZE[0]:
                body.x = WINDOW_SIZE[0] - body.radius
                body.velocity = (-body.velocity[0], body.velocity[1])
            if body.y - body.radius < 0:
                body.y = body.radius
                body.velocity = (body.velocity[0], -body.velocity[1])
            elif body.y + body.radius > WINDOW_SIZE[1]:
                body.y = WINDOW_SIZE[1] - body.radius
                body.velocity = (body.velocity[0], -body.velocity[1])
            # Calculate gravitational force between bodies
            for other_body in self.bodies:
                if body != other_body:
                    dx = other_body.x - body.x
                    dy = other_body.y - body.y
                    distance = (dx ** 2 + dy ** 2) ** 0.5
                    force = (G * body.mass * other_body.mass) / distance ** 2
                    ax = force * dx / distance
                    ay = force * dy / distance

                    # Update velocity with acceleration
                    body.velocity = (body.velocity[0] + ax * dt, body.velocity[1] + ay * dt)

            # Update position with velocity vector
            body.x += body.velocity[0] * dt
            body.y += body.velocity[1] * dt
            pygame.draw.circle(screen, body.color, (int(body.x), int(body.y)), body.radius)
            # Draw velocity vector
            vx, vy = body.velocity
            end_x = int(body.x + vx * VECTOR_SCALE)
            end_y = int(body.y + vy * VECTOR_SCALE)
            pygame.draw.line(screen, (255, 255, 255), (int(body.x), int(body.y)), (end_x, end_y), 2)

            # Print velocity vector module (magnitude) near the body
            velocity_magnitude = (vx ** 2 + vy ** 2) ** 0.5
            font = pygame.font.SysFont(None, 20)
            vel_text = font.render(f"{velocity_magnitude:.1f}", True, (255, 255, 255))
            # Position the text slightly above the body
            text_rect = vel_text.get_rect(center=(int(body.x), int(body.y - body.radius - 10)))
            screen.blit(vel_text, text_rect)


def main():
    pygame.init()
    pygame.display.set_caption(WINDOW_CAPTION)
    screen = pygame.display.set_mode(WINDOW_SIZE, pygame.RESIZABLE)

    sim = Simulation()
    clock = pygame.time.Clock()
    paused = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    paused = not paused

        if not paused:
            dt = clock.get_time() / 1000.0  # delta time in seconds
            sim.draw(screen, dt)
            pygame.display.flip()

        clock.tick(FPS)


if __name__ == "__main__":
    main()
