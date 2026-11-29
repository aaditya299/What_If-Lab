import numpy as np

def compare_estimates(df):
    y=df["exam_score"]
    h=df["study_hours"]
    m=df["motivation"]
    naive=np.polyfit(h,y,1)[0]
    adjusted=np.linalg.lstsq(np.column_stack([np.ones(len(df)),h,m]),y,rcond=None)[0][1]
    return {"naive": naive,"adjusted": adjusted}

