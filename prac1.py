class student:
  print("===Student Class===")

  def __init__(self, name, roll_no, branch):
    self.name = name
    self.roll_no = roll_no
    self.branch = branch

  def study(self):
    print(f"{self.name} is studying python")

  def display(self):
    print(f"Name: {self.name}")
    print(f"Roll Number: {self.roll_no}")
    print(f"Branch: {self.branch}")

Student1 = student("John Doe", "12345", "Computer Science")
Student1.display()

Student2 = student("Jane Smith", "67890", "Electrical Engineering")
Student2.display()

class atm:
  print("===ATM Class===")

  def __init__(self, name, account_number, balance, pin):
    self.name = name
    self.account_number = account_number
    self.__balance = balance
    self.__pin = pin

  def deposit(self, amount):
    self.__balance += amount
    print(f"Deposited: {amount}. New Balance: {self.__balance}")

  def withdraw(self, amount):
    if amount > self.__balance:
      print("Insufficient funds!")
    else:
      self.__balance -= amount
      print(f"Withdrew: {amount}. New Balance: {self.__balance}")

  def verify_pin(self, pin):
    return self.__pin == pin
  
  def display_balance(self):
    print(f"Account Number: {self.account_number}, Balance: {self.__balance}")