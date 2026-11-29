from structural_model import compare_interventions
from visualize import plot_causal_effects
import numpy as np
results=compare_interventions(1000,[6,8,10])
print(results)
plot_causal_effects(results)

from structural_model import simulate
from confounding import compare_estimates

rng = np.random.default_rng(42)
data = simulate(1000, rng)

print(compare_estimates(data))