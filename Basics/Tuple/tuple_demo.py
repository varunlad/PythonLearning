countries = ("India", "USA", "UK", "Australia", "India")
print(countries)

print(countries[2])
print(countries[2:4])

# countries.append("Canada")  # This will raise an AttributeError since tuples are immutable

for country in countries:
    print(country)