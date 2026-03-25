import math
import random


def tanh(x):
    return math.tanh(x)


class Network:
    def __init__(self, n_inputs, n_hidden=16, n_outputs=3):
        self.n_inputs = n_inputs
        self.n_hidden = n_hidden
        self.n_outputs = n_outputs

        self.w1 = [[random.uniform(-1, 1) for _ in range(n_inputs)]
                   for _ in range(n_hidden)]
        self.b1 = [random.uniform(-1, 1) for _ in range(n_hidden)]

        self.w2 = [[random.uniform(-1, 1) for _ in range(n_hidden)]
                   for _ in range(n_outputs)]
        self.b2 = [random.uniform(-1, 1) for _ in range(n_outputs)]

    def forward(self, inputs):
        h = []
        for i in range(self.n_hidden):
            s = self.b1[i]
            for j in range(self.n_inputs):
                s += self.w1[i][j] * inputs[j]
            h.append(tanh(s))

        out = []
        for i in range(self.n_outputs):
            s = self.b2[i]
            for j in range(self.n_hidden):
                s += self.w2[i][j] * h[j]
            out.append(tanh(s))

        return out

    def mutate(self, rate=0.1, strength=0.2):
        for i in range(self.n_hidden):
            for j in range(self.n_inputs):
                if random.random() < rate:
                    self.w1[i][j] += random.uniform(-strength, strength)
            if random.random() < rate:
                self.b1[i] += random.uniform(-strength, strength)

        for i in range(self.n_outputs):
            for j in range(self.n_hidden):
                if random.random() < rate:
                    self.w2[i][j] += random.uniform(-strength, strength)
            if random.random() < rate:
                self.b2[i] += random.uniform(-strength, strength)

    def copy(self):
        new = Network(self.n_inputs, self.n_hidden, self.n_outputs)
        new.w1 = [row[:] for row in self.w1]
        new.b1 = self.b1[:]
        new.w2 = [row[:] for row in self.w2]
        new.b2 = self.b2[:]
        return new


def evolve(population, scores, retain=0.2, mutate_rate=0.1):
    ranked = sorted(zip(population, scores), key=lambda x: x[1], reverse=True)

    survivors = [net for net, score in ranked[:int(len(population) * retain)]]

    new_population = []
    while len(new_population) < len(population):
        parent = random.choice(survivors).copy()
        parent.mutate(rate=mutate_rate)
        new_population.append(parent)

    return new_population, ranked[0][0], ranked[0][1]

