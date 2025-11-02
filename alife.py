"""
Colin Hui
An artificial life simulation.
Rabbits hopping around a field of grass, eating grass
The grass grows back too
Foxes eat the rabbits if they land on the same spot
"""

import random as rnd
import copy
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap

ARRSIZE = 250   # The dimensions of the field
FIGSIZE = 8    # The size of the animation (inches)
INIT_RABBITS = 500  # Initial # of rabbits
INIT_FOXES = 600 # initial # of foxes
GRASS_RATE = 0.09  # Probability that grass grows back at any given location

RABBIT_PARAMS = dict(max_offspring=3,
                     starvation_level=2, reproduction_level=1)
FOX_PARAMS = dict(max_offspring=2,
                  starvation_level=6, reproduction_level=1)

class Animal:
    """ Constructor """
    def __init__(self, animal, max_offspring=1, starvation_level=1, reproduction_level=1):
        self.x = rnd.randrange(0, ARRSIZE)
        self.y = rnd.randrange(0, ARRSIZE)
        self.animal = animal
        self.max_offspring = max_offspring
        self.starvation_level = starvation_level
        self.reproduction_level = reproduction_level
        self.eaten = 0
        self.hunger = 0
        self.alive = True

    def move(self):
        """ Moving up, down, left, right randomly
        In this world the field wraps around """
        self.x = (self.x + rnd.choice([-1, 0, 1])) % ARRSIZE
        self.y = (self.y + rnd.choice([-1, 0, 1])) % ARRSIZE

    def eat(self, amount):
        """ Updating hunger and amount eaten for animals """
        self.eaten += amount
        self.hunger = 0

    def current_hunger(self):
        """ Updating hunger and starvation level for animals """
        if self.eaten == 0:
            self.hunger += 1
        if self.hunger >= self.starvation_level:
            self.alive = False

    def reproduce(self):
        if self.eaten >= self.reproduction_level:
            self.eaten = 0
            return copy.copy(self)  # shallow copy is sufficient

class Field:
    """ A field is a patch of grass with 0 or more rabbits hopping around """

    def __init__(self):
        self.rabbits = []     # a list of rabbit objects
        self.foxes = []       # a list of fox objects
        self.field = np.ones((ARRSIZE, ARRSIZE), dtype=int)

    def initialize_animals(self):
        """ Initialize starting populations """
        for _ in range(INIT_RABBITS):
            self.add_animal(Animal('rabbit', **RABBIT_PARAMS))
        for _ in range(INIT_FOXES):
            self.add_animal(Animal('fox', **FOX_PARAMS))

    def add_animal(self, animal):
        """ New animals getting added to the field """
        if animal.animal == 'rabbit':
            self.rabbits.append(animal)
        else:
            self.foxes.append(animal)

    def move(self):
        """ All the animals move! """
        for animal in self.rabbits + self.foxes:
            if animal.alive:
                animal.move()

    def eat(self):
        """ Rabbits need to eat grass and foxes need to eat rabbits! """

        rabbit_map = {}

        for r in self.rabbits:
            if r.alive:
                r.eat(self.field[r.x, r.y])
                self.field[r.x, r.y] = 0
                pos = (r.x, r.y)
                rabbit_map.setdefault(pos, []).append(r)

        for f in self.foxes:
            if f.alive:
                pos = (f.x, f.y)
                if pos in rabbit_map:
                    f.eat(len(rabbit_map[pos]))
                    for r in rabbit_map[pos]:
                        r.alive = False

    def survive(self):
        """ Animals who eat live to see another day! """
        for animal in self.rabbits + self.foxes:
            animal.current_hunger()
        self.rabbits = [r for r in self.rabbits if r.alive]
        self.foxes = [f for f in self.foxes if f.alive]

    def grow(self):
        """ Grass grows back with some probability at each location """
        regrowth = (np.random.rand(ARRSIZE, ARRSIZE) < GRASS_RATE).astype(int)
        self.field = np.maximum(self.field, regrowth)

    def reproduce(self):
        # Rabbits and foxes reproduce
        new_rabbits, new_foxes = [], []
        for r in self.rabbits:
            if r.alive:
                for _ in range(rnd.randint(1, r.max_offspring)):
                    offspring = r.reproduce()
                    if offspring:
                        new_rabbits.append(offspring)
        for f in self.foxes:
            if f.alive:
                for _ in range(rnd.randint(1, f.max_offspring)):
                    offspring = f.reproduce()
                    if offspring:
                        new_foxes.append(offspring)
        self.rabbits.extend(new_rabbits)
        self.foxes.extend(new_foxes)

    def generation(self):
        """ One generation of animals """
        self.move()
        self.eat()
        self.survive()
        self.reproduce()
        self.grow()

    def overlay(self):
        grid = np.zeros((ARRSIZE, ARRSIZE), dtype=int)
        grid[self.field == 1] = 1
        for r in self.rabbits:
            if r.alive:
                grid[r.x, r.y] = 2
        for f in self.foxes:
            if f.alive:
                grid[f.x, f.y] = 3
        return grid

def animate(i, field, im):
    field.generation()
    im.set_array(field.overlay())    # inject updated data into the image
    plt.title(f"Generation: {i} | Rabbits:"
              f" {len(field.rabbits)} | Foxes: {len(field.foxes)}")
    return im,   # don't forget the comma!

def run_simulation(num_steps=500):
    """ Simulate the generations in the ecosystem """
    field = Field()
    field.initialize_animals()
    rabbit_counts = []
    fox_counts = []

    for _ in range(num_steps):
        field.generation()
        rabbit_counts.append(len(field.rabbits))
        fox_counts.append(len(field.foxes))

        if len(field.rabbits) == 0 or len(field.foxes) == 0:
            break  # Stop early if a species goes extinct

    return rabbit_counts, fox_counts

def plot_population():
    """ Create the plot and run the analysis """
    rabbits, foxes = run_simulation()
    plt.figure(figsize=(10, 6))
    steps = list(range(len(rabbits)))
    plt.plot(steps, rabbits,
             label="Rabbits", color='skyblue', linewidth=2)
    plt.plot(steps, foxes,
             label="Foxes", color='tomato', linewidth=2)
    plt.xlabel("Generation")
    plt.ylabel("Population")
    plt.title("Rabbit and Fox Population Dynamics Over Time")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()

def main():
    field = Field()
    field.initialize_animals()
    cmap = ListedColormap(['black', 'green', 'white', 'red'])

    fig = plt.figure(figsize=(FIGSIZE, FIGSIZE))
    overlay = field.overlay()
    im = plt.imshow(overlay, cmap=cmap, interpolation='nearest', vmin=0, vmax=3)

    cbar = plt.colorbar(im, ticks=[0, 1, 2, 3])
    cbar.ax.set_yticklabels(['Empty', 'Grass', 'Rabbit', 'Fox'])

    ani = animation.FuncAnimation(fig, animate, fargs=(field, im),
                                  frames=1500, interval=5)

    plt.show()
    plot_population()

if __name__ == "__main__":
    main()
