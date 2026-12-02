from structural_model import compare_interventions
from visualize import plot_causal_effects
import numpy as np
from structural_model import simulate
from causal_graph import graph,find_common_causes
from confounding import automatic_adjustment
from confounding import compare_estimates

results=compare_interventions(1000,[6,8,10])
print(results)
plot_causal_effects(results)

rng = np.random.default_rng(42)
data = simulate(1000, rng)

print(compare_estimates(data))
print(find_common_causes(graph, "study_hours", "exam_score"))

result = automatic_adjustment(
    data, graph, "study_hours", "exam_score"
)

print(result)