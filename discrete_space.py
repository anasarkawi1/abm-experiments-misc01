# General ABM Discrete Space Functionality and Utilities
# By Anas Arkawi, 2026.


# As I am basing this ABM framework on the Mesa library, we will take it as our base.
#
# In Mesa, Cells make up the basis for a discrete space. These Cells can have their own properties, and can be used to model certain features like terrain and environmental conditions on a cell-by-cell basis. As opposed to continous space, discrete space lacks percision. However, for our purposes, the percision lost is irrelelvant.
# Cell Agents           -> agents that understand how to exist and move in a Cell Space.
# Fixed Agents          -> agents that are immobile, cemented to a particular cell.
# Grid2DMovingAgent     -> agents with grid-specific movement capabilities.


# Import libraries
from mesa.discrete_space import OrthogonalMooreGrid, CellAgent, Cell


# Base Class Definitions

class GameGrid(OrthogonalMooreGrid[Cell]):
    def __init__(self,
                 dimensions: tuple[int, int],
                 random,
                 *args, **kwargs):
        super().__init__(
            dimensions=dimensions,
            random=random,
            cell_klass=Cell,
            capacity=1,
            *args, **kwargs)

class GameGridCellAgent(CellAgent):
    def __init__(
            self,
            model,
            cell: Cell,
            *args, **kwargs):
        super().__init__(model=model, *args, **kwargs)
        self.cell: Cell = cell
    
    # Move Function
    def move(self):
        # self.cell = self.cell.neighborhood.select_random_cell()
        pass