import pandas as pd
import numpy as np
import statistics as stats
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.DataFrame({
    "age": [25, 30, 35, 40, 45, 50, 55, 60, 65, 70],
    "fare": [100, 150, 200, 250, 300, 350, 400, 450, 500, 550],
    "pclass": [1, 2, 3, 1, 2, 3, 1, 2, 3, 1],
    "gender": ["male", "female", "male", "female", "male", "female", 
                "male", "female", "male", "female"],
})

print(data.head())

mean_age = np.mean(data["age"])
print("mean_age:", mean_age)

mean_fare = np.mean(data["fare"])
print("mean_fare:", mean_fare)

median_age = np.median(data["age"])
print("median_age:", median_age)

median_fare = np.median(data["fare"])
print("median_fare:", median_fare)


mode_age = stats.mode(data["age"])
print("mode_age:", mode_age)

mode_class = stats.mode(data["pclass"])
print("mode_class:", mode_class)

mode_gender = data["gender"].value_counts().index[0]
print("mode_gender:", mode_gender)