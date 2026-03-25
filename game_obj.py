import random
from physics import *


class Player:
    def __init__(self, w, n_rays=20, max_ray=None, speed=4000):
        self.speed = speed*w/1000
        self.radius = w*0.03

        self.x = w/2
        self.y = w/2
        self.dx = 0
        self.dy = 0

        if max_ray is None:
            max_ray = w/4
        self.max_ray = max_ray
        self.n_rays = n_rays
        self.rays = [max_ray for _ in range(n_rays)]

    def update(self, w, ax, ay, dt):
        self.dx += self.speed*ax*dt
        self.dy += self.speed*ay*dt

        if self.x < w/5:
            self.dx += (w/5-self.x)*30 * dt
        if self.x > w-w/5:
            self.dx -= (self.x-w+w/5)*30 * dt
        if self.y < w/5:
            self.dy += (w/5-self.y)*30 * dt
        if self.y > w-w/5:
            self.dy -= (self.y-w+w/5)*30 * dt

        self.x += self.dx*dt
        self.y += self.dy*dt

        self.dx *= 0.9
        self.dy *= 0.9

        for i in range(self.n_rays):
            self.rays[i] = self.max_ray


class Projectile:
    def __init__(self, w, speed=560):
        ang = random.random()*math.pi*2

        self.radius = w*0.015

        self.x = math.cos(ang) * w * math.sqrt(2) + w/2
        self.y = math.sin(ang) * w * math.sqrt(2) + w/2

        self.dx = -math.cos(ang+random.random()*0.2-0.1)*speed*w/1000
        self.dy = -math.sin(ang+random.random()*0.2-0.1)*speed*w/1000

    def update(self, p: Player, dt):
        self.x += self.dx*dt
        self.y += self.dy*dt

        for i, r in enumerate(p.rays):
            d = segment_circle_collision(
                (p.x, p.y),
                (p.x+math.cos(math.pi*2*i/p.n_rays)*p.max_ray, p.y+math.sin(math.pi*2*i/p.n_rays)*p.max_ray),
                (self.x, self.y),
                self.radius
            )
            if not d is None and d < r:
                p.rays[i] = d

        return circle_circle_collision((p.x, p.y), p.radius, (self.x, self.y), self.radius)
