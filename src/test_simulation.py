from structural_model import compare_interventions
from visualize import plot_causal_effects
results=compare_interventions(1000,[6,8,10])
print(results)
plot_causal_effects(results)