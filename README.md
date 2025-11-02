# Homework 5 - Summer 2025
# Predator-Prey Ecosystem Simulation

Using professor's base code in order to create a simulation modeling predator-prey dynamics between rabbits, foxes, and grass in a spatial grid environment.

## Overview

This project simulates a simplified ecosystem where:
- **Rabbits** eat grass to survive and reproduce
- **Foxes** hunt rabbits for food
- **Grass** regrows over time

Animals move randomly on a 250×250 grid, and their interactions create complex population dynamics that mirror real-world predator-prey systems.

## Features

- Real-time animated visualization of the ecosystem
- Population tracking over generations
- Classic predator-prey oscillation patterns
- Configurable parameters for different scenarios

## Installation
```bash
pip install numpy matplotlib
```

## Usage
```bash
python alife.py
```

The simulation will show an animated grid and generate population dynamics plots.

### Color Legend
- **Black**: Empty space
- **Green**: Grass
- **White**: Rabbits
- **Red**: Foxes

## Results

The simulation demonstrates:
- Initial population explosions and crashes
- Gradual stabilization into cyclical equilibrium (after ~150 generations)
- Spatial patterns of predation and recovery zones
- Long-term coexistence between predator and prey populations

## Known Issues

- **Hunger Mechanism**: The current implementation does have an incorrect modeling of hunger levels and starvation mechanics. This can affect the accuracy of  population dynamics

## Author
Colin Hui 