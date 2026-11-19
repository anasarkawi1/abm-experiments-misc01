# General ABM
# By Anas Arkawi, 2026.


# Import modules
import numpy as np
import seaborn as sns
from matplotlib import pyplot as plt
from pprint import pprint


# Import own modules
from model import GameModel
from agent import GameAgent


# Initialise game

agent = GameAgent

model = GameModel(
    GameAgent,
    100,
    (15, 15))

# Run the simulation
for _ in range(100):
    model.step()

agentCounts = np.zeros((
    model.grid.width,
    model.grid.height))


# pprint([cell.agents for cell in model.grid.all_cells.cells])


for cell in model.grid.all_cells:
    if (len(cell.agents) != 0):
        agentCounts[cell.coordinate[0], cell.coordinate[1]] = cell.agents[0].unique_id # type: ignore
    else:
        agentCounts[cell.coordinate] = 0

# Plot using seaborn, with a visual size of 5x5
g = sns.heatmap(agentCounts, cmap="viridis", annot=True, cbar=False, square=True, fmt='g')
# g.figure.set_size_inches(5, 5)
g.set(title="Number of agents on each cell of the grid")

plt.tight_layout()
plt.show();