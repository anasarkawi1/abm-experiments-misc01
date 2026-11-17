# General ABM Agent Definition
# By Anas Arkawi, 2026.


# This file is where the agent is defined. To start, there will only be a single agent definitions. However, as the implementation develops, there will be base classes to properly manage all the functionality.


# Import libraries


# Import own modules
from discrete_space import GameGridCellAgent


# Define the Agent
class GameAgent(GameGridCellAgent):
    def __init__(self,
                 model,
                 cell):
        super().__init__(model=model, cell=cell)

        # Initialise parameters
        self.someVal = self.random.random()

    def interact(self):
        pass