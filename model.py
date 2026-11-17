# General ABM Model Definition
# By Anas Arkawi, 2026.


# This is where the model is defined. Again, as with the Agent class, there will only be a single model class at this stage.


# Import libraries
from mesa.model import Model
import numpy as np

# Import own modules
from discrete_space import GameGrid
from agent import GameAgent


# Model definition
class GameModel(Model):

    @property
    def grid(self) -> GameGrid:
        return self._grid

    @grid.setter
    def grid(self, value):
        if (value is None):
            raise Exception("A Grid has to be initialised!")
        else:
            self._grid = value

    def __init__(self,
                 agent,
                 agentN,
                 dimensions: tuple[int, int]):
        super().__init__(rng=None)
        self.agentCount = agentN

        # Initialise the grid
        self._grid = GameGrid(
            dimensions=dimensions, random=self.random)

        # Create agents
        agents = agent.create_agents(
            self,
            self.agentCount,
            # Randomly select an empty cell as an initial position
            # self.grid.select_random_empty_cell()
            self.random.choices(self.grid.all_cells.cells, k=self.agentCount)
            )

    def step(self):
        self.agents.shuffle_do("move")
        self.agents.do("interact")
