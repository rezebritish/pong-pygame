import sys,pygame
from ball import*
from paddle import*
from settings import*


class Game:
    def __init__(self):
        pygame.init()
        self.font = pygame.font.SysFont("Consolas", int(WIDTH / 20))

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Paddle!")
        self.clock = pygame.time.Clock()
        self.balls = [Ball(1), Ball(-1)]
        self.player_score = 0
        self.opponent_score = 0
        self.winner = None

        self.cc_img = pygame.image.load("CC.png").convert_alpha()
        self.cc_img = pygame.transform.scale(self.cc_img, (130, 128))

        self.lelouch_img = pygame.image.load("lelouch.png").convert_alpha()
        self.lelouch_img = pygame.transform.scale(self.lelouch_img, (130, 128))

        self.player = Paddle(WIDTH - 140, player_speed, self.cc_img)
        self.opponent = Paddle(10, opponent_speed, self.lelouch_img)

        self.bg = pygame.Surface((WIDTH, HEIGHT))
        for y in range(HEIGHT):
            t = y / HEIGHT
            color = (int(15 + 25 * t), int(8 + 4 * t), int(30 + 40 * t))
            pygame.draw.line(self.bg, color, (0, y), (WIDTH, y))


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


    def update(self):
        if self.winner is not None:
            return
        keys_pressed = pygame.key.get_pressed()
        self.player.move_player(keys_pressed)
        target = min(self.balls, key=lambda b: b.rect.x)
        self.opponent.move_opponent(target.rect)
        for ball in self.balls:
            ball.update()
            rebound_players_racket(self.player, ball)
            rebound_opponent_racket(self.opponent, ball)
            self.goal_player(ball)
            self.goal_opponent(ball)
        self.check_winner()


    def draw(self):
        self.screen.blit(self.bg, (0, 0))

        for y in range(0, HEIGHT, 40):
            pygame.draw.rect(self.screen, (65, 40, 95), (WIDTH // 2 - 2, y, 4, 20))

        self.player.draw(self.screen)
        self.opponent.draw(self.screen)
        if self.winner is None:
            for ball in self.balls:
                ball.draw(self.screen)
        player_score_text = self.font.render(str(self.player_score), True, (170, 235, 150))
        opponent_score_text = self.font.render(str(self.opponent_score), True, (160, 70, 230))
        self.screen.blit(player_score_text, player_score_text.get_rect(center=(WIDTH / 2 + 50, 80)))
        self.screen.blit(opponent_score_text, opponent_score_text.get_rect(center=(WIDTH / 2 - 50, 80)))

        if self.winner is not None:
            text = self.font.render(f"{self.winner} wins!", True, (255, 235, 160))
            self.screen.blit(text, text.get_rect(center=(WIDTH / 2, HEIGHT / 2)))

    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw()
            pygame.display.update()
            self.clock.tick(FPS)


    def goal_player(self, ball):
        if ball.rect.x <= 0:
           self.player_score += 1
           ball.reset()


    def goal_opponent(self, ball):
        if ball.rect.x >= WIDTH:
           self.opponent_score += 1
           ball.reset()


    def check_winner(self):
        if self.player_score >= WIN_SCORE:
            self.winner = "C.C"
        if self.opponent_score >= WIN_SCORE:
            self.winner = "Lelouch"
