import matplotlib.pyplot as plt
def plot_causal_effects(results):
    plt.figure(figsize=(8,5))
    plt.plot(results["study_hours"],results["causal_effect"],marker="o")
    plt.axhline(y=0)
    plt.xlabel("Study hours")
    plt.ylabel("Causal effects")
    plt.title("Causal effect")
    plt.grid(True)
    plt.show()

