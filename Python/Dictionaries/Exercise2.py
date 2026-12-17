#Create a dictionary called car with the keys "brand", "model", "year" and values "Honda", "City", 2024
#Print the value of the "model" key
#Add a new key "color" with the value "black"
#Remove the "brand" key using pop()
#Print the dictionary

car = {"brand": "Honda", "model": "City", "year": 2024, "color": "white"}
print(car["model"])
color = "black"
car["color"] = color
car.pop("brand")
print(car)
