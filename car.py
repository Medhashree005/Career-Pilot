class car:
  print("===Car Class===")

  def __init__(self, brand, model, year, price, color,key):
    self.brand = brand
    self.model = model
    self.year = year
    self.price = price
    self.color = color
    self.__key = key

  def display(self):
    print(f"Brand: {self.brand}")
    print(f"Model: {self.model}")
    print(f"Year: {self.year}")
    print(f"Price: {self.price}")
    print(f"Color: {self.color}")


brand = input("Enter Car Brand: ")
model = input("Enter Car Model: ")
year = input("Enter Car Year: ")
price = float(input("Enter Car Price: "))
color = input("Enter Car Color: ")