from collections import defaultdict

city_map = defaultdict(list)
cities = ["Calgary", "Vancouver", "Toronto"]
city2 = ["California", "New work", "Los Angeles"]
city3 = ["New Delhi", "Mumbai", "Bengaluru", "Jaipur"]
city_map["Canada"] = cities
city_map["USA"] = city2
city_map["France"] = city3
x = list(city_map.items())
print(x[1][1][2])
