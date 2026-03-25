import math

from game_obj import *
from renderer import *
from network import *


class GameHuman(Renderer):
    def __init__(self, w, h, text="Python Game - Player mode"):
        super().__init__(w, h, text)

        self.player = Player(w, n_rays=29)
        self.projectiles = []

        self.t_spawn = 0.2
        self.t_last_spawn = self.t_now
        self.max_proj = 20

        self.red = 35

    def update_game(self, ax, ay, dt):
        if self.t_now-self.t_last_spawn >= self.t_spawn:
            self.t_last_spawn = self.t_now
            self.projectiles.append(Projectile(self.w))
            if len(self.projectiles) > self.max_proj:
                self.projectiles.pop(0)

        if self.red > 35:
            self.red -= 2

        self.player.update(self.w, ax, ay, dt)
        for p in self.projectiles:
            if p.update(self.player, dt):
                self.red = 101

    def update_basic(self, rdr, dt):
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

        self.update_game(ax, ay, dt)

    def draw_basic(self, rdr: Renderer):
        self.screen.fill((self.red, 35, 35))
        dw = self.w/20
        for i in range(1, 20):
            pygame.draw.line(self.screen, (30,30,30), (i*dw,0), (i*dw,self.h), max(int(3*self.w/1000), 1))
            pygame.draw.line(self.screen, (30,30,30), (0,i*dw), (self.w,i*dw), max(int(3*self.w/1000), 1))

        px, py = self.player.x, self.player.y

        for i, r in enumerate(self.player.rays):
            if r != self.player.max_ray:
                x_ = r*math.cos(math.pi*2*i/self.player.n_rays)
                y_ = r*math.sin(math.pi*2*i/self.player.n_rays)
                pygame.draw.line(self.screen, (55, 200, 55), (px, py), (px+x_, py+y_), max(int(self.w/250), 1))

        pygame.draw.circle(self.screen, (0, 0, 100), (px+self.w/500, py+self.w/500), self.player.radius)
        pygame.draw.circle(self.screen, (55, 55, 200), (px, py), self.player.radius)
        pygame.draw.circle(self.screen, (0, 0, 100), (px, py), self.player.radius, max(int(self.w/500), 1))

        for p in self.projectiles:
            pygame.draw.circle(self.screen, (100, 0, 0), (p.x+self.w/500, p.y+self.w/500), p.radius)
            pygame.draw.circle(self.screen, (200, 55, 55), (p.x, p.y), p.radius)

        pygame.display.flip()


class GameNetwork(GameHuman):
    def __init__(self, w, h, text="Python Game - Network mode"):
        super().__init__(w, h, text)

        self.net = Network(32, 16, 3)
        self.n_hit = 0
        self.energy = 0
        self.score = 0
        self.fitness = 0

        self.t_last_print = self.t_now

    def update_basic(self, rdr, dt):

        ang = math.atan2(self.player.dy, self.player.dx)
        speed = math.sqrt(self.player.dx**2 + self.player.dy**2)
        inputs = [r/self.player.max_ray for r in range(self.player.n_rays)] + [speed, math.cos(ang), math.sin(ang)]

        vel, cos, sin = self.net.forward(inputs)

        ax, ay = vel*cos, vel*sin

        self.update_game(ax, ay, dt)

        self.energy += abs(vel)/100
        if self.red == 101:
            self.n_hit += 1
        self.score = self.n_hit/self.t_now
        self.fitness = -self.score*10 - self.energy

        if self.t_now-self.t_last_print >= 2:
            self.t_last_print = self.t_now
            print(f"Fitness : {self.fitness}")

        if self.t_now >= 10:
            self.running = False


class GameSim:
    def __init__(self, w):
        self.player = Player(w, 29)
        self.projectiles = []
        self.t_spawn = 0.2
        self.t_last_spawn = 0
        self.t_now = 0
        self.red = 35

        self.n_hit = 0
        self.energy = 0

        self.w = w

    def step(self, net, dt):
        self.t_now += dt

        # spawn projectiles
        if self.t_now - self.t_last_spawn >= self.t_spawn:
            self.t_last_spawn = self.t_now
            self.projectiles.append(Projectile(self.w))
            if len(self.projectiles) > 20:
                self.projectiles.pop(0)

        # inputs
        ang = math.atan2(self.player.dy, self.player.dx)
        speed = math.sqrt(self.player.dx**2 + self.player.dy**2)
        inputs = [r/self.player.max_ray for r in self.player.rays] + [speed, math.cos(ang), math.sin(ang)]

        vel, cos, sin = net.forward(inputs)
        ax, ay = vel*cos, vel*sin

        # update player + projectiles
        self.player.update(self.w, ax, ay, dt)
        for p in self.projectiles:
            if p.update(self.player, dt):
                self.n_hit += 1

        self.energy += abs(vel)/100

    def compute_fitness(self):
        score = self.n_hit / max(self.t_now, 0.1)
        return -score*10 - self.energy
