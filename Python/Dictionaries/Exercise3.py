#Create a dictionary called car with the keys "brand", "model", "year" and values "BMW", "X-SERIES", 2024
#Print the value of the "model" key
#Add a new key "color" with the value "green"
#Remove the "brand" key using pop()
#Print the dictionary

car = {"brand": "BMW", "model": "X-SERIES", "year": 2024}
print(car["model"])
color = "green"
car["color"] = color
car.pop("brand")
print(car)