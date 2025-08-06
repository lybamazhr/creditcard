import creditcard

card1 = creditcard.CreditCard("Laiba", "Meezan Bank", 12345678912, 10000)
print("customer name:",card1.get_customer())
updated_name = card1.set_customer("Dua")
print("now customer name is:",card1.get_customer())


