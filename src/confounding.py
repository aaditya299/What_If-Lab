import numpy as np
from causal_graph import find_common_causes

def compare_estimates(df):
    y=df["exam_score"]
    h=df["study_hours"]
    m=df["motivation"]
    naive=np.polyfit(h,y,1)[0]
    adjusted=np.linalg.lstsq(np.column_stack([np.ones(len(df)),h,m]),y,rcond=None)[0][1]
    return {"naive": naive,"adjusted": adjusted}

def automatic_adjustment(df, graph, treatment, outcome):
    confounders = find_common_causes(graph, treatment, outcome)
    cols = [np.ones(len(df)), df[treatment]] + [df[c] for c in confounders]
    X = np.column_stack(cols)
    y = df[outcome]
    coef = np.linalg.lstsq(X, y, rcond=None)[0][1]
    return {
    "adjusted_effect": coef,
    "confounders": confounders
    }

