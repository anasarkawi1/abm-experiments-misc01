# General ABM
# By Anas Arkawi, 2026.


# Import modules
import numpy as np
import seaborn as sns
from matplotlib import pyplot as plt


# Import own modules
from model import GameModel
from agent import GameAgent


# Initialise game

agent = GameAgent

model = GameModel(
    GameAgent,
    100,
    (10, 10))

# Run the simulation
for _ in range(50):
    model.step()

agentCounts = np.zeros((
    model.grid.width,
    model.grid.height))

for cell in model.grid.all_cells.cells:
    print(cell.agents)
    if (len(cell.agents) != 0):
        agentCounts[cell.coordinate] = cell.agents[0].unique_id
    else:
        agentCounts[cell.coordinate] = np.nan

# Plot using seaborn, with a visual size of 5x5
g = sns.heatmap(agentCounts, cmap="viridis", annot=True, cbar=False, square=True)
# g.figure.set_size_inches(5, 5)
g.set(title="Number of agents on each cell of the grid")

plt.tight_layout()
plt.show();