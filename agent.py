# General ABM Agent Definition
# By Anas Arkawi, 2026.


# This file is where the agent is defined. To start, there will only be a single agent definitions. However, as the implementation develops, there will be base classes to properly manage all the functionality.


# Import libraries
import numpy as np

# Import own modules
from discrete_space import GameGridCellAgent


# Define the Agent
class GameAgent(GameGridCellAgent):
    def __init__(self,
                 model,
                 cell):
        super().__init__(model=model, cell=cell)

        # Initialise parameters

        # Some arbitrary value to
        self.spectrumPos = self.random.uniform(-1, 1)

    def interact(self):
        # Get the neighbourhood
        otherCells = self.cell.neighborhood.cells
        closestDistance = 2
        closestCell = None
        for cell in otherCells:
            if (len(cell.agents) != 0):
                currentDistance = cell.agents[0].spectrumPos - self.spectrumPos # type: ignore
                if (currentDistance < closestDistance) and (currentDistance > 0):
                    closestDistance = currentDistance
                    closestCell = cell
                elif (currentDistance < 0):
                    # Find cells that are further than you
                    pass

        # Check if a cell was found
        if (closestCell is not None):
            emptyNearestCell = closestCell.neighborhood.select(lambda x: True if x.is_empty else False, at_most=1)
            if(len(emptyNearestCell.cells) != 0):
                self.cell = emptyNearestCell.cells[0]