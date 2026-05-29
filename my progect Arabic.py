print("Welcome new user")
data_user = input("We will take some data from you. Would you allow us to: ")
if data_user == "yes":
    print("Welcome to our program")
    name = input("Enter username:")
    print("Welcome" + "," + name)
    age = input("Enter your age :")
    print("your age " "," + age)
    country = input("Enter the name of your country :")
    print("your name : " + name + "," + "your age :" + age + "," + "your  country :" + country)
    print("Our program mentions some specific cars With the power of its engines")
elif data_user == "no":
    print("thank you")
    import sys
    sys.exit()
else:
    print("Please write yes or no correctly 😊")
    import sys
    sys.exit()
   # program
print("In our program, cars are divided into categories")
cars = ["Electric cars", "Sedans cars", "SUVs", "Sports cars", "Luxury cars"]
print(cars)
answer = input("Enter the type of car you want :")
if answer == "Electric cars":
    print("Tesla Model Y")
    print("Hyundai Ioniq 5")
    print("Lucid Air")
    print("Welcome to the second part of the program 😍")
    print("We will mention the car specifications for you in this section")
    answer = input("Enter the car you want :")
    if answer == "Tesla Model Y":
        print("Length: 4,790 mm", "Width: 1,920 mm")
        print("Height: 1,624 mm", "Height from ground: 167 mm")
        print(
            "Expected price in 2025:In the Chinese market:The price starts at 263,500 Chinese yuan (about 35,"
            "900 US dollars) for the rear-wheel drive version Reuters")
        print(
            "As for Thailand, the price starts from 1,769,000 Thai baht (about 50,000 US dollars) for the rear-wheel "
            "drive version.")
        print(
            "Note: Prices and details mentioned may vary based on the local market and applicable taxes and fees. It "
            "is recommended to check with your local Tesla dealer for the latest information.")
    elif answer == "Hyundai Ioniq 5":
        print("Length: 4,635 mm")
        print("Width: 1,890 mm")
        print("Height: 1,605 mm")
        print("Wheelbase: 3,000 mm")
        print("Height from ground: 160 mm")

elif answer == "Sedans cars":
    print("Toyota Camry")
    print("Honda Accord")
    print("Hyundai Sonata")
elif answer == "SUVs":
    print("Kia Telluride")
    print("Toyota RAV4")
    print("Jeep Grand Cherokee")
elif answer == "Sports cars":
    print("Porsche 911")
    print("Chevrolet Corvette")
    print("BMW M4")
elif answer == "Luxury cars":
    print("Mercedes-Benz S-Class")
    print("BMW 7 Series")
    print("Audi A8")
else:
    print("There is no this category of cars in our program ,I'm sorry about this 😢")
    import sys
    sys.exit()
