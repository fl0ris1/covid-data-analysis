import pandas as pd

data = pd.read_csv("covid_data.csv")

#drop rows where the Continent or Country column has missing values (NaN)

data.dropna(subset=["Province_State"], inplace=True)
print(f"Data after dropping rows without columns:")
print(data.head())

#find the total number of cumaltivie confirmed cases and deaths globally till date
deaths = data["Deaths"].sum()
print(f"The total number of confirmed deaths is: {deaths} deaths")

confirmed_cases = data["Confirmed"].sum()
print(f"The total number of confirmed cases is: {confirmed_cases} cases")

#identify the top 5 countries with the highest number of cumulative confirmed cases

country = data.groupby("Country_Region")["Confirmed"].sum().sort_values(ascending=False)
print(f"The top 5 countries with the most confirmed cases {country.head()}")

