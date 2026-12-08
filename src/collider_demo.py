import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
study_hours = rng.normal(6, 2, 10000)
family_income = rng.normal(50000, 15000, 10000)
scholarship_score = (
    study_hours * 5
    - family_income / 10000
    + rng.normal(0, 2, 10000)
)
scholarship = (scholarship_score > 25).astype(int)

data = pd.DataFrame({
    "study_hours": study_hours,
    "family_income": family_income,
    "scholarship": scholarship
})
overall_corr=data["study_hours"].corr(data["family_income"])
filtered=data[data["scholarship"]==1]
filtered_corr=filtered["study_hours"].corr(filtered["family_income"])

print("Overall correlation: ",overall_corr)
print("Scholarship==1 correlation:",filtered_corr)

not_filtered = data[data["scholarship"] == 0]
not_filtered_corr = not_filtered["study_hours"].corr(
    not_filtered["family_income"]
)

print("Scholarship == 0:", not_filtered_corr)