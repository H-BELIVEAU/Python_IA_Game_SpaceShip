from game_obj import *
from renderer import *


class Game(Renderer):
    def __init__(self, w, h):
        super().__init__(w, h)

        self.player = Player(w, n_rays=29)
        self.projectiles = []

        self.t_spawn = 0.2
        self.t_last_spawn = self.t_now
        self.max_proj = 20

        self.red = 35

    def update_basic(self, rdr, dt):
        if self.t_now-self.t_last_spawn >= self.t_spawn:
            self.t_last_spawn = self.t_now
            self.projectiles.append(Projectile(self.w))
            if len(self.projectiles) > self.max_proj:
                self.projectiles.pop(0)

        ax = 0
        ay = 0
        if self.keylistener.get(pygame.K_z):
            ay -= 1
        if self.keylistener.get(pygame.K_s):
            ay += 1
        if self.keylistener.get(pygame.K_q):
            ax -= 1
        if self.keylistener.get(pygame.K_d):
            ax += 1

        if self.red > 35:
            self.red -= 2

        self.player.update(self.w, ax, ay, dt)
        for p in self.projectiles:
            if p.update(self.player, dt):
                self.red = 101

    def draw_basic(self, rdr):
        self.screen.fill((self.red, 35, 35))
        dw = self.w/20
        for i in range(1, 20):
            pygame.draw.line(self.screen, (30,30,30), (i*dw,0), (i*dw,self.h), 3)
            pygame.draw.line(self.screen, (30,30,30), (0,i*dw), (self.w,i*dw), 3)

        px, py = self.player.x, self.player.y

        for i, r in enumerate(self.player.rays):
            x_ = r*math.cos(math.pi*2*i/self.player.n_rays)
            y_ = r*math.sin(math.pi*2*i/self.player.n_rays)
            pygame.draw.line(self.screen, (0, 105, 0) if r == self.player.max_ray else (55, 200, 55), (px, py), (px+x_, py+y_), 2)

        pygame.draw.circle(self.screen, (0, 0, 100), (px+self.w/500, py+self.w/500), self.player.radius)
        pygame.draw.circle(self.screen, (55, 55, 200), (px, py), self.player.radius)
        pygame.draw.circle(self.screen, (0, 0, 100), (px, py), self.player.radius, 1)

        for p in self.projectiles:
            pygame.draw.circle(self.screen, (100, 0, 0), (p.x+self.w/500, p.y+self.w/500), p.radius)
            pygame.draw.circle(self.screen, (200, 55, 55), (p.x, p.y), p.radius)

        pygame.display.flip()
