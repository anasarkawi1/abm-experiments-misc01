# This is the started example provided by the mesa module documentation.

# Module imports
import numpy as np
import pandas as pd
import seaborn as sns
import mesa


class MoneyAgent(mesa.Agent):
    def __init__(self, model):
        # Initialise the parent class
        super().__init__(model)
        # Initialise the agent's wealth
        self.wealth = 1

    def exchange(self):
        # Check if there is money
        if (self.wealth > 0):
            otherAgent = self.random.choice(self.model.agents)
            if otherAgent is not None:
                otherAgent.wealth += 1
                self.wealth -= 1

    def interact(self):
        self.exchange()

class MoneyModel(mesa.Model):
    def __init__(self, n=10, rng=None, interactionMethod="interact"):
        super().__init__(rng=rng)
        self.num_agents = n
        self.interactionMethod = interactionMethod
        # Create the Agents
        # Notice: the model is given directly from the `self` object of this current class
        MoneyAgent.create_agents(model=self, n=n)

    def step(self):
        self.agents.shuffle_do(self.interactionMethod)


# Run simulation
model = MoneyModel(10)
for _ in range(30):
    model.step()


agent_wealth = [a.wealth for a in model.agents]
g = sns.histplot(agent_wealth, discrete=True)
g.set(
    title="Wealth Distribution", xlabel="Wealth", ylabel="Number of Agents"
    );