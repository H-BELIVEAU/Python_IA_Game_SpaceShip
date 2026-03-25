import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "1"

import matplotlib.pyplot as plt
from games import *
from network import *
from multiprocessing import Pool


def eval_net(args):
    net, w = args
    sim = GameSim(w)

    while sim.t_now < 10:
        sim.step(net, dt=0.05)

    return sim.compute_fitness()


def train_generation(population, w):
    args = [(net, w) for net in population]

    with Pool() as p:
        scores = p.map(eval_net, args)

    # On calcule best et mean ici
    best_score = max(scores)
    mean_score = sum(scores) / len(scores)

    new_pop, best_net, _ = evolve(population, scores)

    return new_pop, best_net, best_score, mean_score



# ---------------------------------------------------------
# 🚀 TOUT CE QUI EST GRAPHIQUE DOIT ÊTRE ICI
# ---------------------------------------------------------
if __name__ == "__main__":

    # --- Graphique ---
    plt.ion()
    fig, ax = plt.subplots()

    best_history = []
    mean_history = []

    line_best, = ax.plot([], [], label="Best fitness")
    line_mean, = ax.plot([], [], label="Mean fitness")

    ax.set_xlabel("Generation")
    ax.set_ylabel("Fitness")
    ax.legend()

    # --- Entraînement ---
    population = [Network(32, 16, 3) for _ in range(100)]

    for gen in range(200):
        population, best_net, best_score, mean_score = train_generation(population, w=800)

        best_history.append(best_score)
        mean_history.append(mean_score)

        # Mise à jour du graphique
        line_best.set_xdata(range(len(best_history)))
        line_best.set_ydata(best_history)

        line_mean.set_xdata(range(len(mean_history)))
        line_mean.set_ydata(mean_history)

        ax.relim()
        ax.autoscale_view()

        plt.pause(0.001)

        print(f"Génération {gen} | Best = {best_score:.3f} | Mean = {mean_score:.3f}")

    # --- Test du meilleur réseau ---
    game = GameNetwork(1000, 1000)
    game.net = population[0]
    game.run()
