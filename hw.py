import pandas as pd

data = pd.read_csv("covid_data.csv")

us_data=data[data["Country_Region"] == "US"]
print(us_data.head())

overall_mortalityrate = (data.groupby("Country_Region")["Deaths"].sum()/data.groupby("Country_Region")["Confirmed"].sum())*100
print(f"The overall mortality rate for each country is: {overall_mortalityrate}")

remaining_cases = (data["Confirmed"].sum() - data["Deaths"].sum() - data["Recovered"].sum())
print(f"remaining cases:\n{remaining_cases.head()}")



