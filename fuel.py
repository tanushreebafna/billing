def calculate_fueltype():
    litres = float(input("Quantity in litres: "))
    prices = float(input("Price per litre: "))
    fuel_type = input("Petrol/Diesel: ")

    total = litres * prices

    print("Quantity in litres:", litres)
    print("Price per litre:", prices)
    print("Petrol/Diesel:", fuel_type)
    print("Total fuel cost:", total)


if __name__ == "__main__":
    calculate_fueltype()