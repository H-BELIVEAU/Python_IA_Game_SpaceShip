import pygame
import math


class Renderer:
    def __init__(self, w, h, text, fps=60, flags=0):
        if not pygame.get_init():
            pygame.init()

        self.w = w
        self.h = h
        self.fps = fps

        self.screen = pygame.display.set_mode((w, h), flags)
        self.clock = pygame.time.Clock()
        pygame.display.set_caption(text)

        self.keylistener = {}
        self.running = False

        self.t_now = 0.0

    def treat_events(self):
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                self.running = False
                return
            elif e.type == pygame.KEYDOWN:
                self.keylistener[e.key] = True
            elif e.type == pygame.KEYUP:
                self.keylistener[e.key] = False

    def update_basic(self, rdr, dt):
        if rdr.t_now >= 5:
            rdr.t_now = 0

    def draw_basic(self, rdr):
        rdr.screen.fill((0, 0, 0))
        rect = pygame.Rect(rdr.w/4, rdr.h/4, rdr.w/2, rdr.h/2)
        pygame.draw.arc(rdr.screen, (255, 0, 0), rect, 0, math.pi*2*rdr.t_now/5, 6)
        pygame.display.flip()

    def run(self, update_f=None, draw_f=None):
        if update_f is None:
            update_f = self.update_basic
        if draw_f is None:
            draw_f = self.draw_basic

        self.t_now = 0.0
        self.running = True
        while self.running:
            dt = self.clock.tick(self.fps)/1000
            self.t_now += dt

            update_f(self, dt)
            draw_f(self)

            self.treat_events()

    def __del__(self):
        pygame.quit()


if __name__ == "__main__":
    rdr = Renderer(500, 500)
    rdr.run()
