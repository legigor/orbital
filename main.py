import pygame
import sys

WINDOW_SIZE = (800, 600)
WINDOW_CAPTION = "Gravitational Attraction"

def main():
    pygame.init()
    pygame.display.set_caption(WINDOW_CAPTION)
    screen = pygame.display.set_mode(WINDOW_SIZE, pygame.RESIZABLE)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                return

        screen.fill((0, 0, 0))
        pygame.draw.circle(screen, (255, 140, 0), (200, 200), 50)
        pygame.display.flip()


if __name__ == "__main__":
    main()
