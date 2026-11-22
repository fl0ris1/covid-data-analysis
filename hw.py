import pandas as pd

data = pd.read_csv("covid_data.csv")

us_data=data[data["Country_Region"] == "US"]
print(us_data.head())
top_US_states = us_data("Confirmed").sort_values(ascending=False)
print(top_US_states.head())