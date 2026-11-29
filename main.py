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

#find the total number of unique countries and territories listed in the dataset#

"""countries = []
for i in range(765):
    if data.iloc[i,1] not in countries:
        countries.append(data.iloc[1,i])

print(len(countries))"""

unique_countries = data["Country_Region"].nunique()
print(f"The total number of unique countries or territories is: {unique_countries}")


"""find the overall mortality rate (percentage of deaths among confirmed cases) for each Country"""

#(deaths/confirmed)*100

overall_mortalityrate = (data.groupby("Country_Region")["Deaths"].sum()/data.groupby("Country_Region")["Confirmed"].sum())*100
print(f"The overall mortality rate for each country is: {overall_mortalityrate}")

"""#Find all countries where active cases account for more than 20% of confirmed cases."""

#find country with highest recovery rate
overall_recoveryrate=(data.groupby("Country_Region")["Recovered"].sum()/data.groupby("Country_Region")["Confirmed"].sum())*100
highest_recoveryrate=overall_recoveryrate.max()
highest_recovery_country = overall_recoveryrate.idxmax()
print(f"Country with the highest recovery rate is {highest_recovery_country} with a recovery rate of {highest_recoveryrate}%")


"""Display records for countries whose names start with the letter 'A'."""

data=pd.read_csv("covid_data.csv")
countries_a = data[data["Country_Region"].str.startswith("A",na=False)]
print(f"THe records for countries which fist letter startsd with a\n{countries_a}") 

data=pd.read_csv("covid_data.csv")
countries_a = data[data["Country_Region"].str.startswith("A",na=False)]
print(f"THe records for countries which fist letter startsd with a\n{countries_a}") 

#Create a new column called Remaining_Cases by subtracting recovered cases and deaths from confirmed cases.
data["remaining_cases"] = (data["Confirmed"] - (data["Deaths"] + data["Recovered"]))
print(f"\nThe remaining cases are:")

print(data.head())

"""Display countries where recovered cases are greater than 50,000 but active cases are less than 10,000."""
country50k10 = data[(data["Recovered"] > 50000) & (data["Active"] < 10000)]
print(f"\nThe countries where recovered cases are >50000 but active cases are <10000 are:")
print(f"{country50k10}")

"Display all the records for NL."
nlrecords = data[data["Country_Region"] == "Netherlands"]
print(f"\nThe records of the Netherlands: {nlrecords}")

"""Group the dataset by Province_State and calculate the total confirmed cases for each province/state."""
province_states=(data.groupby("Province_State")["Confirmed"].sum())
print(f"\nThe total total confirmed cases of each province: {province_states}")

"""Find all countries where active cases account for more than 20% of confirmed cases."""
#activecases = data[((data["Active"].sum() / data["Confirmed"].sum())*100) > 20]
activeCasesPercentage = (data["Active"] / data["Confirmed"]) *100
higher20 = data[activeCasesPercentage>20]
print(f"The countries where active cases account for more than 20 percent of confirmed cases: {higher20}")
