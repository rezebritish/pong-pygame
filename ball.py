import pygame,random
from settings import*

class Ball:
    def __init__(self, y_dir=1):
        self.rect = pygame.Rect(WIDTH / 2 - 10, HEIGHT / 2 - 10, 20, 20)
        self.x_speed = random.choice([-x_speed, x_speed])
        self.y_speed = y_speed * y_dir
        self.shine = 0
        self.trail = []

    def update(self):
        if self.rect.top <= 0:
            self.y_speed = abs(self.y_speed)  # always down
        if self.rect.bottom >= HEIGHT:
            self.y_speed = -abs(self.y_speed)

        self.trail.append(self.rect.center)
        if len(self.trail) > 12:
            self.trail.pop(0)

        self.rect.x += self.x_speed * BALL_SCALE
        self.rect.y += self.y_speed * BALL_SCALE

        if self.shine > 0:
            self.shine -= 1


    def draw(self, screen):
        glow = pygame.Surface((60, 60), pygame.SRCALPHA)
        pygame.draw.circle(glow, (255, 210, 90, 40), (30, 30), 30)
        pygame.draw.circle(glow, (255, 210, 90, 90), (30, 30), 20)
        screen.blit(glow, glow.get_rect(center=self.rect.center))
        pygame.draw.circle(screen, (255, 235, 160), self.rect.center, 10)

        for i, pos in enumerate(self.trail):
            t = (i + 1) / len(self.trail)
            dot = pygame.Surface((24, 24), pygame.SRCALPHA)
            pygame.draw.circle(dot, (255, 210, 90, int(80 * t)), (12, 12), int(10 * t))
            screen.blit(dot, dot.get_rect(center=pos))

        if self.shine > 0:
            t = self.shine / 30
            radius = int(10 + (1 - t) * 30)
            ring = pygame.Surface((100, 100), pygame.SRCALPHA)
            pygame.draw.circle(ring, (255, 120, 50, int(200 * t)), (50, 50), radius, 3)
            screen.blit(ring, ring.get_rect(center=self.rect.center))


    def reset(self):
        self.rect.center = (WIDTH / 2, HEIGHT / 2)
        self.x_speed = random.choice([-x_speed, x_speed])
        self.y_speed = random.choice([-y_speed, y_speed])
        self.trail.clear()
