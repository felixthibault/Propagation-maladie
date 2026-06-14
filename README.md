# Disease Propagation Simulation (Évolution_maladie)

## Project Overview
This Python project simulates the **spread of a disease through a population** in a 2D spatial environment. It models how illness propagates based on distance, contagion probability, and infection stages, providing real-time visualization of the epidemic's evolution. Il y a une option pour changer d'une population uniforme à une population distribuée aléatoirement 
dans un graphique. Les variables sont fixées par moi-même, donc sentez-vous à l'aise de modifier les valeurs.
Maths that are behind are completely self-created, so you can edit them as you want. This project is complete for me. The next step could be that the population has random speeds, like a Brownian motion.
## Features
- **Population Distribution**: Creates populations with either uniform or random spatial distribution
- **Distance-Based Transmission**: Disease spread depends on proximity between individuals
- **Contagion Mechanics**: Implements probabilistic transmission based on:
  - Distance between individuals
  - Contagion status (sick vs. healthy)
  - Random infection probability for borderline cases
- **Infection Stages**: Tracks disease progression with a contagion timer
- **Real-Time Visualization**: Plots living individuals as colored dots:
  - 🟢 **Green**: Sick individuals
  - 🔴 **Red**: Healthy individuals
- **Continuous Simulation**: Runs recursive updates to show disease evolution over time

## Key Parameters
| Parameter | Default | Description |
|-----------|---------|-------------|
| `Taille_graphique` | 100 | Size of the 2D simulation space |
| `Temps_contagion` | 15 | Duration (ticks) a person remains contagious |
| `Puissance_maladie` | 10 | Maximum distance for disease transmission |
| `facteur_distance` | 2 | Weight factor for distance-based probability |
| `Densite_population` | 2 | Population density (for uniform distribution) |

## Main Classes
- **`Position`**: Stores (x, y) coordinates of individuals
- **`Personne`**: Represents a person with position, health status, and infection stage

## Core Functions
- `population_uniforme()`: Creates uniformly distributed population with patient zero at origin
- `population_aleatoire()`: Creates randomly distributed population
- `generer_probabilite()`: Calculates transmission probability based on distances
- `generer_contagion()`: Determines who can infect whom
- `multiplication_matrice_etats()`: Computes infection risk for each individual
- `update()`: Main simulation loop—updates infections, visualizes, and recurses

## How It Works
1. **Initialization**: Populates the space with healthy individuals and one contagious person
2. **Distance Calculation**: Computes distances between all pairs
3. **Probability Matrix**: Determines transmission likelihood (inversely proportional to distance)
4. **Contagion Matrix**: Identifies valid transmission pairs (sick → healthy only)
5. **Risk Assessment**: Combines probability and contagion matrices
6. **State Updates**: 
   - Healthy individuals near the sick may become infected
   - Infected individuals progress through recovery stages
   - Fully recovered individuals return to healthy status
7. **Visualization**: Plots current state and repeats

## Requirements
- Python 3.x
- `matplotlib` (for visualization)
- `random`, `math` (standard library)

## Usage
```bash
python Évolution_maladie.py
```

The program will display a series of plots showing the disease spread in real-time. Each plot shows the current state of the population with sick (green) and healthy (red) individuals.

## Notes
- The population is **immobile**—individuals do not move during the simulation
- To use random distribution instead of uniform, uncomment `population_aleatoire()` in the `main()` function
- The simulation runs infinitely; close plot windows to observe progression or modify code to add stopping conditions
- Graph display can be toggled on/off by commenting/uncommenting the initial visualization code

## Possible Extensions
- Add movement to individuals
- Implement multiple disease strains
- Add immunity/vaccination mechanics
- Create statistics tracking (infection curves, peak timing)
- Export data for analysis
